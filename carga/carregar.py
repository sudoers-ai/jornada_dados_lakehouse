# -*- coding: utf-8 -*-
"""Carga da disciplina Lakehouse.

Prepara o ambiente para a trilha, de forma deterministica (semente fixa):

  * cria o bucket do lago no MinIO;
  * carrega o Data Warehouse (schema dw): os numeros OFICIAIS do painel da Liga,
    que a sua camada gold vai ter que bater;
  * cria o schema lab: as suas respostas (lab.resposta) e os documentos que a
    etapa de catalogo governa (lab.documento).

O lago (as camadas bronze, silver e gold) e trabalho SEU: a carga nao o cria.

    python -m carga.carregar            # cria o que faltar (nao apaga nada seu)
    python -m carga.carregar --limpar   # APAGA o lago e o DW e refaz do zero
"""
import sys

import pandas as pd

from gerador import loja_liga
from liga import lago
from liga.banco import conexao

V, C, F = "\033[92m", "\033[90m", "\033[0m"


def _fonte():
    df = pd.DataFrame(loja_liga.pedidos())
    df["dt_pedido"] = pd.to_datetime(df["dt_pedido"]).dt.date
    return df


def dw(cur, limpar):
    if limpar:
        cur.execute("DROP SCHEMA IF EXISTS dw CASCADE")
    cur.execute("CREATE SCHEMA IF NOT EXISTS dw")
    cur.execute("SELECT to_regclass('dw.pedidos')")
    if cur.fetchone()[0] is not None:
        return False
    ped = _fonte()
    # dw.pedidos: a fonte da verdade (o que o lago deve ter depois de limpo)
    cur.execute("""CREATE TABLE dw.pedidos (
        id_pedido int PRIMARY KEY, dt_pedido date, id_heroi int, id_produto int,
        categoria text, qtd int, valor numeric, uf text, status text)""")
    _copiar(cur, "dw.pedidos", ped[["id_pedido", "dt_pedido", "id_heroi", "id_produto",
                                     "categoria", "qtd", "valor", "uf", "status"]])
    # dw.faturamento_dia: o painel oficial (gold de referencia) -- so pagos, por dia e uf
    pagos = ped[ped["status"] == "pago"].copy()
    pagos["dia"] = pagos["dt_pedido"].astype(str)
    gold = (pagos.groupby(["dia", "uf"])
            .agg(qtd_pedidos=("id_pedido", "count"), faturamento=("valor", "sum"))
            .reset_index())
    cur.execute("""CREATE TABLE dw.faturamento_dia (
        dia text, uf text, qtd_pedidos int, faturamento numeric,
        PRIMARY KEY (dia, uf))""")
    _copiar(cur, "dw.faturamento_dia", gold)
    return True


def lab(cur, limpar):
    if limpar:
        cur.execute("DROP SCHEMA IF EXISTS lab CASCADE")
    cur.execute("CREATE SCHEMA IF NOT EXISTS lab")
    cur.execute("""CREATE TABLE IF NOT EXISTS lab.resposta (
        etapa int, chave text, valor_num double precision, valor_txt text,
        gravado_em timestamptz DEFAULT now(), PRIMARY KEY (etapa, chave))""")
    cur.execute("SELECT to_regclass('lab.documento')")
    if cur.fetchone()[0] is None:
        cur.execute("""CREATE TABLE lab.documento (
            id int PRIMARY KEY, titulo text, corpo text, origem text)""")
        docs = [
            (1, "Politica de troca da loja da Liga", "Trocas em ate 30 dias com o emblema de compra.", "juridico"),
            (2, "Manual da capa anti-chamas", "Lavar a frio. Nao usar sob lava.", "produto"),
            (3, "Guia de tamanhos de botas", "Do 36 ao 48; heroi voador: meio numero a menos.", "produto"),
            (4, "Codigo de conduta do heroi cliente", "Sem uso de poderes no caixa.", "juridico"),
            (5, "Perguntas frequentes de entrega", "Entrega por teleporte em capitais; demais, 3 dias.", "suporte"),
            (6, "Politica de dados e privacidade", "O CPF do heroi so aparece para o time de fraude.", "juridico"),
        ]
        cur.executemany("INSERT INTO lab.documento VALUES (%s,%s,%s,%s)", docs)
    return True


def _copiar(cur, tabela, df):
    import io
    buf = io.StringIO()
    df.to_csv(buf, index=False, header=False)
    buf.seek(0)
    cur.copy_expert("COPY %s FROM STDIN WITH (FORMAT csv)" % tabela, buf)


def main():
    limpar = "--limpar" in sys.argv
    print("%spreparando o lago (MinIO) ...%s" % (C, F), flush=True)
    lago.criar_bucket()
    if limpar:
        lago.apagar_tudo()
        lago.criar_bucket()
    con = conexao()
    try:
        cur = con.cursor()
        criou_dw = dw(cur, limpar)
        lab(cur, limpar)
    finally:
        con.close()
    cur2 = conexao().cursor()
    cur2.execute("SELECT count(*) FROM dw.pedidos")
    nped = cur2.fetchone()[0]
    cur2.execute("SELECT count(*) FROM dw.faturamento_dia")
    ngold = cur2.fetchone()[0]
    print("%s✅ ambiente pronto.%s DW: %s pedidos e %s linhas no painel (dw.faturamento_dia)."
          % (V, F, nped, ngold))
    if criou_dw:
        print("   O lago comeca vazio: as camadas bronze, silver e gold sao trabalho seu (trilha).")
    print("   Primeira vez? Abra trilha/01_o_pantano/README.md")


if __name__ == "__main__":
    main()
