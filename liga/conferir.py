# -*- coding: utf-8 -*-
"""
A prova de cada etapa.

    make conferir e=5        (no terminal)
    conferir(5)              (no notebook)
    make conferir            (todas)

A conferencia olha o ESTADO do lago e do DW, nao o que voce digitou. Como os
dados sao deterministicos (semente fixa), os numeros oficiais vivem no Data
Warehouse (schema dw), carregado pela carga. A sua camada gold tem que bater
com ele, celula a celula. Onde a etapa pede uma MEDICAO sua (quantas linhas a
leitura suja devolveu, quantos arquivos sobraram), a resposta fica em
lab.resposta: sem ela, a prova nao fecha -- nenhuma etapa passa so por subir o
ambiente.
"""
import math
import sys

import pandas as pd

from liga import lago
from liga.banco import A, C, F, N, R, V, conexao, sql
from liga.etapas import ETAPAS, NOME, pasta, notebook
from liga.resposta import minha_resposta


# --------------------------------------------------------------- utilidades
def _val(consulta):
    con = conexao()
    try:
        cur = con.cursor()
        cur.execute(consulta)
        linha = cur.fetchone()
        return linha[0] if linha else None
    finally:
        con.close()


def _fmt(n):
    try:
        return "{:,}".format(int(n)).replace(",", ".")
    except (TypeError, ValueError):
        return str(n)


def _raw_esperado():
    """Quantas linhas o bronze cru deve ter: carga A (dias ate o 50o) + carga B
    (a partir do 46o), com os 5 dias de sobreposicao contados duas vezes."""
    f = lago.fonte()
    dias = sorted(f["dt_pedido"].dt.date.unique())
    corte_a, corte_b = dias[49], dias[45]
    a = (f["dt_pedido"].dt.date <= corte_a).sum()
    b = (f["dt_pedido"].dt.date >= corte_b).sum()
    return int(a + b)


class Rel:
    def __init__(self):
        self.linhas, self.pend = [], []

    def ok(self, t):
        self.linhas.append("  %s✅%s %s" % (V, F, t))

    def erro(self, t, *det):
        self.pend.append(t)
        self.linhas.append("  %s❌%s %s" % (R, F, t))
        for d in det:
            self.linhas.append("       %s" % d)

    def aviso(self, t):
        self.linhas.append("  %s⚠️  %s%s" % (A, t, F))


def _sem_zero(n):
    return "%g" % n


def _exige_tabela(rel, nome, etapa):
    if not lago.existe(nome):
        rel.erro("a tabela %s ainda nao existe no lago" % nome,
                 "ela nasce na etapa %d: preencha a célula «Sua vez» de %s e %s" % (etapa, notebook(etapa), _rodar(etapa)))
        return False
    return True


def _rodar(etapa):
    # as etapas 1 e 2 gravam os dados antes da «Sua vez»: so vale rodar tudo de novo
    return "rode o notebook desde a primeira célula" if etapa in (1, 2) else "rode o notebook até o fim"


def _exige_resposta(rel, etapa, chave, como):
    v = minha_resposta(etapa, chave)
    if v is None:
        rel.erro("falta a sua resposta: %s" % chave, como,
                 "preencha a célula «Sua vez» de %s e %s" % (notebook(etapa), _rodar(etapa)))
    return v


def _numero(v):
    """v como numero; None quando e texto ou nao e um numero."""
    try:
        n = float(v)
    except (TypeError, ValueError):
        return None
    return n if math.isfinite(n) else None


def _exige_numero(rel, etapa, chave, como):
    v = _exige_resposta(rel, etapa, chave, como)
    if v is None:
        return None
    n = _numero(v)
    if n is None:
        rel.erro("falta um número em %s: o que foi gravado não é um número" % chave, como,
                 "preencha a célula «Sua vez» de %s e %s" % (notebook(etapa), _rodar(etapa)))
    return n


# ------------------------------------------------------------------ etapas
def e1(rel):
    objs = [o for o in lago.listar("pantano/") if o.endswith(".parquet")]
    if not objs:
        rel.erro("nao ha arquivos Parquet soltos em pantano/ no lago",
                 "rode o notebook %s: ele grava as duas cargas como arquivos soltos" % notebook(1))
        return
    rel.ok("as duas cargas foram gravadas como %d arquivos Parquet soltos (pantano/)" % len(objs))
    verdade = int(_val("SELECT count(*) FROM dw.pedidos"))
    suja = _exige_numero(rel, 1, "leitura_suja",
                         "é o número de linhas que o relatório leu com a pasta no meio da escrita")
    if suja is None:
        return
    f = lago.fonte()
    dias = sorted(f["dt_pedido"].dt.date.unique())
    if suja != int((f["dt_pedido"].dt.date <= dias[49]).sum()):
        rel.erro("a sua leitura (%s) nao e a da pasta antes de a carga B terminar" % _fmt(suja),
                 "conte com o codigo e rode o notebook desde a primeira célula: ela esvazia a pasta")
    elif suja == verdade:
        rel.erro("a leitura suja (%s) bateu com a verdade (%s)" % (_fmt(suja), _fmt(verdade)),
                 "sem isolamento, uma leitura no meio da escrita NAO deveria bater; rode o notebook desde a primeira célula")
    else:
        rel.ok("a leitura suja devolveu %s, e a verdade sao %s pedidos: o pantano nao isola nada"
               % (_fmt(suja), _fmt(verdade)))


def e2(rel):
    if not _exige_tabela(rel, "bronze/pedidos", 2):
        return
    v = lago.versao("bronze/pedidos")
    if v < 1:
        rel.erro("bronze/pedidos esta na versao %d: faltou a 2a carga (append)" % v, _rodar(2))
    else:
        rel.ok("bronze/pedidos na versao %d: cada carga virou uma transacao" % v)
    # a versao 1 (as duas cargas) e imutavel: continua valendo mesmo depois de etapas adiante
    esperado = _raw_esperado()
    try:
        rows_v1 = len(lago.ler("bronze/pedidos", versao=1))
    except Exception:      # noqa: BLE001
        rows_v1 = None
    if rows_v1 != esperado:
        rel.erro("a versao 1 do bronze tem %s linhas, esperado %s (as duas cargas, como chegaram)"
                 % (_fmt(rows_v1), _fmt(esperado)),
                 "o bronze guarda o dado COMO CHEGOU: carga A + carga B, inclusive os dias repetidos",
                 _rodar(2))
    else:
        rel.ok("a versao 1 do bronze tem %s linhas: as duas cargas inteiras, como chegaram" % _fmt(esperado))
    f = lago.fonte()
    dias = sorted(f["dt_pedido"].dt.date.unique())
    carga_a = int((f["dt_pedido"].dt.date <= dias[49]).sum())
    lido = _exige_numero(rel, 2, "leitura_delta",
                         "é o número de linhas que o relatório leu durante a 2a carga")
    if lido is not None and lido != carga_a:
        rel.erro("a sua leitura (%s) nao e a de uma versao fechada (a carga A inteira)"
                 % _fmt(lido),
                 "no Delta, toda leitura ve uma VERSAO fechada: ou so a carga A, ou as duas, nunca a metade",
                 _rodar(2))
    elif lido is not None:
        rel.ok("a leitura durante a 2a carga devolveu %s: a versao fechada da carga A, sem sujeira" % _fmt(carga_a))


def _colunas(nome):
    return set(lago.schema_colunas(nome))


def e3(rel):
    if not _exige_tabela(rel, "silver/pedidos", 3):
        return
    silver = lago.ler("silver/pedidos")
    verdade = int(_val("SELECT count(*) FROM dw.pedidos"))
    faltam = {"id_pedido", "dt_pedido", "valor", "uf", "status"} - _colunas("silver/pedidos")
    if faltam:
        rel.erro("faltam colunas no contrato da silver: %s" % ", ".join(sorted(faltam)))
    if len(silver) != verdade:
        rel.erro("silver/pedidos tem %s linhas, esperado %s (um pedido por id, sem repetidos)"
                 % (_fmt(len(silver)), _fmt(verdade)),
                 "a silver tira a sujeira do bronze: deduplicar por id_pedido")
    else:
        rel.ok("silver/pedidos: %s linhas, um pedido por id (sem os repetidos das duas cargas)" % _fmt(len(silver)))
    if silver["id_pedido"].duplicated().any():
        rel.erro("ha id_pedido repetido na silver: o grao e um pedido por linha")
    removidas = _exige_numero(rel, 3, "duplicadas_removidas",
                              "são as linhas repetidas que a silver removeu (bronze - silver)")
    if removidas is not None:
        esperado = _raw_esperado() - verdade
        if removidas != esperado:
            rel.erro("voce gravou %s linhas removidas, e nao bateu" % _fmt(removidas),
                     "conte o bronze das duas cargas (versao=1, sem a reexportacao da etapa 4) menos a silver")
        else:
            rel.ok("a silver removeu %s linhas repetidas (os dias que as duas cargas trouxeram)" % _fmt(esperado))


def e4(rel):
    for nome in ("bronze/pedidos", "silver/pedidos"):
        if not lago.existe(nome):
            rel.erro("%s nao existe (faca as etapas 2 e 3 antes)" % nome)
            return
    if "canal" not in _colunas("bronze/pedidos"):
        rel.erro("bronze/pedidos ainda nao tem a coluna nova 'canal'",
                 "rode %s: ele reingere os ultimos dias com a coluna, por evolucao de esquema" % notebook(4))
        return
    bronze, silver = lago.ler("bronze/pedidos"), lago.ler("silver/pedidos")
    if "canal" not in silver.columns:
        rel.erro("a silver nao foi repromovida com a coluna 'canal'",
                 "preencha a célula «Sua vez» de %s e rode o notebook" % notebook(4))
        return
    verdade = int(_val("SELECT count(*) FROM dw.pedidos"))
    if len(silver) != verdade:
        rel.erro("a silver ficou com %s linhas (esperado %s): a carga nova nao pode duplicar pedidos"
                 % (_fmt(len(silver)), _fmt(verdade)),
                 "a carga antiga e a nova convivem no bronze; na silver, deduplicar mantem um por id")
    else:
        rel.ok("a silver segue com %s linhas: a carga antiga e a nova convivem sem duplicar" % _fmt(verdade))
    com = int(silver["canal"].notna().sum())
    gravado = _exige_numero(rel, 4, "linhas_com_canal", "são as linhas da silver com canal preenchido")
    if gravado is not None and com == 0:
        rel.erro("nenhuma linha da silver tem canal: a reingestao nao chegou na silver")
    elif com != len({i for i, tem in zip(bronze["id_pedido"], bronze["canal"].notna()) if tem}):
        rel.erro("ha pedido na silver sem o canal que o bronze ja tem",
                 "quando o pedido aparece duas vezes, fica a linha com canal preenchido")
    elif gravado is not None and gravado != com:
        rel.erro("voce gravou %s linhas com canal, e nao bateu" % _fmt(gravado),
                 "conte na silver de agora (nao no bronze) as linhas com canal preenchido e grave de novo")
    elif gravado is not None:
        rel.ok("%s linhas da silver ja tem canal; as antigas ficam nulas, e tudo bem" % _fmt(com))


def _gold_bate_dw(rel, nome="gold/faturamento_dia", versao=None):
    gold = lago.ler(nome, versao=versao).copy()
    dwg = sql("SELECT dia, uf, qtd_pedidos, faturamento FROM dw.faturamento_dia")
    faltam = {"dia", "uf", "qtd_pedidos", "faturamento"} - set(gold.columns)
    if faltam:
        rel.erro("faltam colunas na gold: %s" % ", ".join(sorted(faltam)))
        return False
    gold["dia"] = gold["dia"].astype(str)
    dwg["dia"] = dwg["dia"].astype(str)
    g = gold[["dia", "uf", "qtd_pedidos", "faturamento"]].copy()
    g["qtd_pedidos"] = g["qtd_pedidos"].astype(int)
    g["faturamento"] = g["faturamento"].astype(float).round(2)
    dwg["qtd_pedidos"] = dwg["qtd_pedidos"].astype(int)
    dwg["faturamento"] = dwg["faturamento"].astype(float).round(2)
    if len(g) != len(dwg):
        rel.erro("a tabela %s tem %s linhas, e o painel do DW tem %s" % (nome, _fmt(len(g)), _fmt(len(dwg))),
                 "a gold e faturamento por dia e uf, so dos pedidos pagos" if nome == "gold/faturamento_dia"
                 else "ela é uma cópia da gold: com a gold certa (etapa 5), rode %s desde a primeira célula" % notebook(8))
        return False
    juntas = g.merge(dwg, on=["dia", "uf"], suffixes=("_sua", "_dw"), how="outer", indicator=True)
    so_sua = (juntas["_merge"] == "left_only").sum()
    so_dw = (juntas["_merge"] == "right_only").sum()
    if so_sua or so_dw:
        rel.erro("as chaves (dia, uf) da gold nao sao as do painel do DW",
                 "sobram %s na sua gold, faltam %s do DW" % (_fmt(so_sua), _fmt(so_dw)))
        return False
    diff = juntas[(juntas["qtd_pedidos_sua"] != juntas["qtd_pedidos_dw"]) |
                  ((juntas["faturamento_sua"] - juntas["faturamento_dw"]).abs() > 0.01)]
    if len(diff):
        ex = diff.iloc[0]
        rel.erro("%s linhas da gold nao batem com o painel do DW" % _fmt(len(diff)),
                 "exemplo: dia=%s uf=%s -> sua gold: %s pedidos / R$ %s; DW: %s pedidos / R$ %s"
                 % (ex["dia"], ex["uf"], int(ex["qtd_pedidos_sua"]), ex["faturamento_sua"],
                    int(ex["qtd_pedidos_dw"]), ex["faturamento_dw"]))
        return False
    rel.ok("a gold bate com o painel do DW: %s linhas, mesmo numero em cada (dia, uf)" % _fmt(len(g)))
    return True


def e5(rel):
    if not _exige_tabela(rel, "gold/faturamento_dia", 5):
        return
    _gold_bate_dw(rel)


def e6(rel):
    if not _exige_tabela(rel, "gold/faturamento_dia", 5):
        return
    if not _gold_bate_dw(rel):
        rel.erro("a gold esta diferente do painel",
                 "um MERGE com a chave errada estraga outros dias: refaça a gold em %s e depois rode %s" % (notebook(5), notebook(6)))
        return
    v = lago.versao("gold/faturamento_dia")
    if v < 1:
        rel.erro("a gold nao registrou a carga incremental (versao %d)" % v,
                 "a carga do dia e um MERGE: ela cria uma nova versao da gold")
    else:
        rel.ok("a gold tem historico de versoes (%d): a carga incremental foi um MERGE" % v)
    proc = _exige_numero(rel, 6, "linhas_processadas",
                         "são as linhas que a carga incremental processou (so o ultimo dia)")
    um_dia = int(_val("SELECT count(*) FROM dw.faturamento_dia WHERE dia = (SELECT max(dia) FROM dw.faturamento_dia)"))
    if proc is not None and proc != um_dia:
        rel.erro("a incremental processou %s linhas, e isso nao e um dia so" % _fmt(proc),
                 "a graca do incremental e processar SO o que mudou: um dia, nao os 90")
    elif proc is not None:
        rel.ok("a carga incremental processou so %s linhas (um dia), e a gold segue certa" % _fmt(proc))


def _versao_de_antes_do_erro(v):
    """A versao v existe, tem a gold certa e houve um DELETE depois dela.
    Vale mesmo que a gold tenha sido refeita pelo notebook 05."""
    apagou = [h["version"] for h in lago.historico("gold/faturamento_dia") if h["operation"] == "DELETE"]
    if v != int(v) or v < 0 or not any(d > v for d in apagou):
        return False
    return _gold_bate_dw(Rel(), versao=int(v))


def e7(rel):
    if not _exige_tabela(rel, "gold/faturamento_dia", 5):
        return
    hist = len(lago.historico("gold/faturamento_dia"))
    if not _gold_bate_dw(rel):
        rel.erro("depois do DELETE errado, a gold ainda nao voltou ao certo",
                 "use a viagem no tempo: na célula «Sua vez» de %s, escolha no histórico a versão certa" % notebook(7))
        return
    v = _exige_numero(rel, 7, "versao_restaurada", "é a versao para onde voce restaurou a gold")
    if v is None:
        return
    if not _versao_de_antes_do_erro(v):
        rel.erro("a versao %s nao e uma versao certa da gold anterior a um DELETE" % _fmt(v),
                 "a gold esta certa, mas a sua resposta nao: na célula «Sua vez» de %s, leia o histórico e escolha de novo"
                 % notebook(7))
    else:
        rel.ok("a gold voltou ao certo pela versao %s (viagem no tempo), com %d versoes no historico"
               % (_fmt(v), hist))


def e8(rel):
    if not _exige_tabela(rel, "gold/faturamento_part", 8):
        return
    atual = lago.arquivos("gold/faturamento_part")
    antes = _exige_numero(rel, 8, "arquivos_antes", "são os arquivos que a tabela tinha ANTES de compactar")
    depois = _exige_numero(rel, 8, "arquivos_depois", "são os arquivos que ficaram DEPOIS de compactar")
    if antes is None or depois is None:
        return
    antes, depois = int(antes), int(depois)
    if depois != atual:
        rel.erro("voce gravou %s arquivos depois, mas nao bate com a tabela agora" % _fmt(depois),
                 "confira com lago.arquivos('gold/faturamento_part') depois de compactar")
    elif antes <= depois:
        rel.erro("antes (%s) nao e maior que depois (%s): a compactacao tem que reduzir arquivos"
                 % (_fmt(antes), _fmt(depois)))
    elif _gold_bate_dw(rel, "gold/faturamento_part"):
        rel.ok("compactacao: de %s para %s arquivos, com a tabela particionada por uf"
               % (_fmt(antes), _fmt(depois)))


def e9(rel):
    for nome, etapa in (("governanca/catalogo", 9), ("governanca/documentos", 9)):
        if not lago.existe(nome):
            rel.erro("%s ainda nao existe" % nome,
                     "preencha a célula «Sua vez» de %s (donos e permissões) e rode o notebook" % notebook(9))
            return
    cat = lago.ler("governanca/catalogo")
    alvo = {"bronze/pedidos", "silver/pedidos", "gold/faturamento_dia", "gold/faturamento_part"}
    faltam = alvo - set(cat.get("tabela", pd.Series(dtype=str)).astype(str))
    if faltam:
        rel.erro("o catalogo nao cobre todas as tabelas do lago: faltam %s" % ", ".join(sorted(faltam)))
    for col in ("dono", "versao", "permissao"):
        if col not in cat.columns:
            rel.erro("o catalogo nao tem a coluna '%s' (todo dado precisa de dono, versao e permissao)" % col)
            return
    vazios = cat[cat[["dono", "versao", "permissao"]].isna().any(axis=1)
                 | (cat["dono"].astype(str).str.strip() == "") | (cat["permissao"].astype(str).str.strip() == "")]
    if len(vazios):
        rel.erro("ha tabelas no catalogo sem dono, versao ou permissao (%s)" % _fmt(len(vazios)))
    elif not faltam:
        rel.ok("o catalogo cobre as %d tabelas do lago, cada uma com dono, versao e permissao" % len(alvo))
    permitidas = {"publico", "interno", "restrito"}
    if not set(cat["permissao"].astype(str)) <= permitidas:
        rel.erro("ha tabela com permissao fora das tres (publico, interno ou restrito)")
    docs = lago.ler("governanca/documentos")
    esperado_docs = int(_val("SELECT count(*) FROM lab.documento"))
    if len(docs) != esperado_docs:
        rel.erro("ha %s documentos governados, esperado %s (um por documento da loja)"
                 % (_fmt(len(docs)), _fmt(esperado_docs)))
    elif ("permissao" not in docs.columns or docs["permissao"].isna().any()
          or not set(docs["permissao"].astype(str)) <= permitidas):
        rel.erro("todo documento precisa de uma permissao (publico, interno ou restrito)",
                 "preencha permissao_doc na célula «Sua vez» de %s, um para cada id" % notebook(9))
    elif (docs.loc[docs["id"] == _val("SELECT id FROM lab.documento WHERE corpo LIKE '%CPF%'"), "permissao"] != "restrito").any():
        rel.erro("o documento que fala de dado pessoal esta aberto demais", "leia o texto de cada documento e escolha de novo")
    else:
        rel.ok("os %s documentos estao prontos para o RAG: cada um com dono, origem e permissao" % _fmt(esperado_docs))


def e10(rel):
    # o desenho usa as MEDICOES do aluno: a decisao tem que ser coerente com o que ele mediu
    formato = _exige_resposta(rel, 10, "formato", "é o formato de tabela escolhido para o lakehouse")
    part = _exige_resposta(rel, 10, "particionar_gold_por", "é a coluna que particiona a gold")
    ganho = _exige_numero(rel, 10, "ganho_compactacao", "é o ganho de compactacao que voce mediu (antes / depois)")
    if None in (formato, part, ganho):
        return
    if not str(formato).strip().lower().startswith("delta"):
        rel.erro("o formato '%s' nao e o das tabelas do seu lago" % formato, "veja com que formato as etapas 2 a 8 gravaram")
    if str(part).strip().lower() != "uf":
        rel.erro("a gold nao esta particionada por '%s'" % part, "volte ao notebook da etapa 8")
    a = _numero(minha_resposta(8, "arquivos_antes"))
    d = _numero(minha_resposta(8, "arquivos_depois"))
    if a and d:
        esperado = round(a / d, 1)
        if abs(ganho - esperado) > 0.1:
            rel.erro("o ganho de compactacao que voce registrou (%s) nao bate com o que mediu na etapa 8"
                     % _sem_zero(ganho), "a decisao do desenho tem que usar as SUAS medicoes")
        else:
            rel.ok("o ganho de compactacao (%s x) e o que voce mediu na etapa 8: a decisao usa os seus numeros"
                   % esperado)
    else:
        rel.erro("faca a etapa 8 (custo e desempenho) para o desenho usar a medicao de compactacao")


_CHECKS = {1: e1, 2: e2, 3: e3, 4: e4, 5: e5, 6: e6, 7: e7, 8: e8, 9: e9, 10: e10}


def conferir(etapa=None):
    conferiu(etapa, silencioso=False)


def conferiu(etapa=None, silencioso=True):
    if etapa in (None, "", "todas"):
        return all([conferiu(n, silencioso) for n, _, _ in ETAPAS])
    try:
        etapa = int(etapa)
        assert 1 <= etapa <= len(ETAPAS)
    except (ValueError, AssertionError):
        print("%s❌ Nao conheco a etapa '%s'.%s Use um numero de 1 a %d." % (R, etapa, F, len(ETAPAS)))
        return False
    rel = Rel()
    try:
        _CHECKS[etapa](rel)
    except Exception as e:      # noqa: BLE001
        rel.erro("a conferencia parou: %s" % (str(e).splitlines() or [repr(e)])[0][:160],
                 "o lago (MinIO) e o DW estao no ar? make status")
    if not silencioso:
        print()
        print("%sConferindo a etapa %d%s  %s(%s)%s" % (N, etapa, F, C, NOME[etapa], F))
        print()
        print("\n".join(rel.linhas))
        print()
        if rel.pend:
            print("%s   🧭 Travou? Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve.\n"
                  "   Leia o «Se travar» do curso, rode make conferir e=%d para ver o que falta e peça ajuda na Recepção da Liga (o grupo em que você entra pelo link que o Cogno te envia\n"
                  "   no privado ao entrar na Liga): cole essa saída e marque o Oráculo.\n"
                  "   Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.%s"
                  % (C, etapa, F))
            print()
            print("   %sRoteiro: %s/README.md%s" % (C, pasta(etapa), F))
            print("%s❌ %d pendencia(s) na etapa %d.%s Corrija e confira de novo." % (R, len(rel.pend), etapa, F))
        else:
            print("%s✅ Etapa %d concluida!%s" % (V, etapa, F))
        print()
    return not rel.pend


def main():
    return 0 if conferiu(sys.argv[1] if len(sys.argv) > 1 else "todas", silencioso=False) else 1


if __name__ == "__main__":
    raise SystemExit(main())
