# -*- coding: utf-8 -*-
"""O lago: o armazenamento de objetos (MinIO) e as tabelas Delta.

Um motor LEVE de Delta Lake (delta-rs, escrito em Rust) le e escreve tabelas
Delta direto no MinIO, sem cluster. O DuckDB faz as consultas analiticas.
Tudo isto cabe numa maquina de 8 GB.

Atalhos para os notebooks e para a conferencia:

    lago.escrever("bronze/pedidos", df, mode="append")   grava uma tabela Delta
    lago.ler("bronze/pedidos")                            le como DataFrame
    lago.ler_da_etapa("silver/pedidos", 3)                le, ou avisa qual etapa cria a tabela
    lago.dt("bronze/pedidos")                             a DeltaTable (versao, historico, merge...)
    lago.versao("bronze/pedidos")                         o numero da versao atual
    lago.existe("bronze/pedidos")                         a tabela ja existe?
    lago.arquivos("gold/faturamento_dia")                 quantos arquivos de dados a tabela tem
    lago.fonte()                                          a origem: todos os pedidos exportados pela loja
    lago.duck()                                           uma conexao DuckDB
"""
import io
import os

import boto3
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
from deltalake import DeltaTable, write_deltalake

from gerador import loja_liga
from liga.etapas import notebook

BUCKET = "lakehouse"


def so():
    """As opcoes de armazenamento que o delta-rs usa para falar com o MinIO."""
    return {
        "AWS_ENDPOINT_URL": os.getenv("AWS_ENDPOINT_URL", "http://minio:9000"),
        "AWS_ACCESS_KEY_ID": os.getenv("AWS_ACCESS_KEY_ID", "lakehouse"),
        "AWS_SECRET_ACCESS_KEY": os.getenv("AWS_SECRET_ACCESS_KEY", "lakehouse-senha"),
        "AWS_REGION": os.getenv("AWS_REGION", "us-east-1"),
        "AWS_ALLOW_HTTP": "true",
        # single-writer, uso de aula: dispensa o servico de trava externo do S3
        "AWS_S3_ALLOW_UNSAFE_RENAME": "true",
    }


def uri(nome):
    return "s3://%s/%s" % (BUCKET, nome.strip("/"))


# ------------------------------------------------------------------ MinIO cru
def s3():
    return boto3.client("s3", endpoint_url=os.getenv("AWS_ENDPOINT_URL", "http://minio:9000"),
                        aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID", "lakehouse"),
                        aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY", "lakehouse-senha"),
                        region_name=os.getenv("AWS_REGION", "us-east-1"))


def criar_bucket():
    cli = s3()
    nomes = [b["Name"] for b in cli.list_buckets().get("Buckets", [])]
    if BUCKET not in nomes:
        cli.create_bucket(Bucket=BUCKET)


def apagar_tudo():
    """Esvazia o bucket (usado pela carga --limpar)."""
    cli = s3()
    try:
        objs = cli.list_objects_v2(Bucket=BUCKET).get("Contents", [])
    except cli.exceptions.NoSuchBucket:
        return
    while objs:
        cli.delete_objects(Bucket=BUCKET, Delete={"Objects": [{"Key": o["Key"]} for o in objs]})
        tok = cli.list_objects_v2(Bucket=BUCKET)
        objs = tok.get("Contents", [])


def apagar_prefixo(prefixo):
    cli = s3()
    chaves = [{"Key": k} for k in listar(prefixo)]
    for i in range(0, len(chaves), 1000):
        cli.delete_objects(Bucket=BUCKET, Delete={"Objects": chaves[i:i + 1000]})


def listar(prefixo):
    cli = s3()
    saida, tok = [], None
    while True:
        kw = dict(Bucket=BUCKET, Prefix=prefixo)
        if tok:
            kw["ContinuationToken"] = tok
        r = cli.list_objects_v2(**kw)
        saida += [o["Key"] for o in r.get("Contents", [])]
        if not r.get("IsTruncated"):
            return saida
        tok = r.get("NextContinuationToken")


# ----------------------------------------------------- parquet solto (o pantano)
def escrever_parquet(chave, df):
    """Grava UM arquivo Parquet solto no MinIO (sem transacao, sem catalogo)."""
    buf = io.BytesIO()
    pq.write_table(pa.Table.from_pandas(df, preserve_index=False), buf)
    s3().put_object(Bucket=BUCKET, Key=chave, Body=buf.getvalue())


def ler_parquet(prefixo):
    """Le e empilha TODOS os arquivos Parquet sob um prefixo (como um leitor
    ingenuo faria num diretorio de arquivos soltos)."""
    cli = s3()
    partes = []
    for chave in listar(prefixo):
        if chave.endswith(".parquet"):
            corpo = cli.get_object(Bucket=BUCKET, Key=chave)["Body"].read()
            partes.append(pq.read_table(io.BytesIO(corpo)).to_pandas())
    return pd.concat(partes, ignore_index=True) if partes else pd.DataFrame()


# -------------------------------------------------------------------- Delta
def _arrow(dados):
    if isinstance(dados, pd.DataFrame):
        return pa.Table.from_pandas(dados, preserve_index=False)
    return dados


def escrever(nome, dados, mode="overwrite", partition_by=None, schema_mode=None):
    write_deltalake(uri(nome), _arrow(dados), mode=mode, partition_by=partition_by,
                    schema_mode=schema_mode, storage_options=so())


def dt(nome):
    return DeltaTable(uri(nome), storage_options=so())


def existe(nome):
    return DeltaTable.is_deltatable(uri(nome), storage_options=so())


def ler(nome, versao=None):
    t = DeltaTable(uri(nome), storage_options=so(), version=versao)
    return t.to_pandas()


def ler_da_etapa(nome, etapa):
    """A tabela que nasce na «Sua vez» de outra etapa: o DataFrame, ou None com o aviso."""
    if existe(nome):
        return ler(nome)
    print("  ainda falta a tabela %s: faça a «Sua vez» da etapa %d (%s)" % (nome, etapa, notebook(etapa)))
    return None


def versao(nome):
    return dt(nome).version()


def historico(nome):
    return dt(nome).history()


def arquivos(nome):
    """Quantos arquivos de dados a tabela Delta tem agora (importa para custo)."""
    return len(dt(nome).files())


def schema_colunas(nome):
    return [c.name for c in dt(nome).schema().fields]


# ------------------------------------------------------------------- a origem
def fonte(ate=None, desde=None):
    """Os pedidos exportados pela loja (a origem transacional), como DataFrame.

    ate / desde: recortam por data (datetime.date), para as cargas incrementais."""
    df = pd.DataFrame(loja_liga.pedidos())
    df["dt_pedido"] = pd.to_datetime(df["dt_pedido"])
    if ate is not None:
        df = df[df["dt_pedido"] <= pd.Timestamp(ate)]
    if desde is not None:
        df = df[df["dt_pedido"] >= pd.Timestamp(desde)]
    return df.reset_index(drop=True)


# ------------------------------------------------------------------- DuckDB
def duck():
    """Uma conexao DuckDB ja apontada para o MinIO (le Parquet e Delta do lago)."""
    import duckdb
    con = duckdb.connect()
    o = so()
    con.execute("INSTALL httpfs; LOAD httpfs;")
    con.execute("SET s3_endpoint='%s'" % o["AWS_ENDPOINT_URL"].replace("http://", "").replace("https://", ""))
    con.execute("SET s3_access_key_id='%s'" % o["AWS_ACCESS_KEY_ID"])
    con.execute("SET s3_secret_access_key='%s'" % o["AWS_SECRET_ACCESS_KEY"])
    con.execute("SET s3_use_ssl=false; SET s3_url_style='path';")
    return con
