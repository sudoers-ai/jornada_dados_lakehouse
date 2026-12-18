# -*- coding: utf-8 -*-
"""j3: a gold do relatorio ficou com dezenas de arquivos pequenos; compactar."""
from liga import lago
from liga.banco import sql
from liga.cenarios import Recusa

PREFIXO = "chamados/j3"
LIMITE = 12


def abrir():
    g = sql("SELECT dia, uf, qtd_pedidos, faturamento FROM dw.faturamento_dia")
    if g.empty:
        raise Recusa("o DW nao esta carregado. Rode no terminal: make carregar")
    g["dia"] = g["dia"].astype(str)
    primeiro = True
    for d in sorted(g["dia"].unique()):            # um arquivo por dia: muitos pequenos
        lago.escrever(PREFIXO + "/gold", g[g["dia"] == d],
                      mode=("overwrite" if primeiro else "append"), partition_by=["uf"])
        primeiro = False


def desfazer():
    lago.apagar_prefixo(PREFIXO + "/")


def conferir(aberto_em):
    if not lago.existe(PREFIXO + "/gold"):
        raise Recusa("a tabela do chamado sumiu: abra de novo (make cenario c=j3)")
    r = []
    rows = len(lago.ler(PREFIXO + "/gold"))
    n_dw = int(sql("SELECT count(*) AS n FROM dw.faturamento_dia")["n"][0])
    arquivos = lago.arquivos(PREFIXO + "/gold")
    if rows != n_dw:
        r.append((False, "a gold tem %d linhas, o painel tem %d: compactar nao pode mudar os dados"
                  % (rows, n_dw)))
    else:
        r.append((True, "os dados continuam inteiros: %d linhas" % rows))
    if arquivos > LIMITE:
        r.append((False, "a tabela ainda tem %d arquivos (compacte para %d ou menos)" % (arquivos, LIMITE)))
    else:
        r.append((True, "a tabela foi compactada: %d arquivos (antes eram dezenas)" % arquivos))
    return r
