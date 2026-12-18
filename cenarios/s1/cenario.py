# -*- coding: utf-8 -*-
"""s1: a gold e reescrita (overwrite) toda carga. Cada overwrite deixa os
   arquivos da versao anterior no armazenamento. Os dados sao os mesmos, mas o
   espaco ocupado cresceu varias vezes: faltou liberar as versoes antigas."""
from liga import lago
from liga.banco import sql
from liga.cenarios import Recusa

PREFIXO = "chamados/s1"
REESCRITAS = 8


def _gold():
    g = sql("SELECT dia, uf, qtd_pedidos, faturamento FROM dw.faturamento_dia")
    if g.empty:
        raise Recusa("o DW nao esta carregado. Rode no terminal: make carregar")
    g["dia"] = g["dia"].astype(str)
    g["faturamento"] = g["faturamento"].astype(float)
    return g


def _parquets():
    return [k for k in lago.listar(PREFIXO + "/gold") if k.endswith(".parquet")]


def abrir():
    g = _gold()
    for _ in range(REESCRITAS):                  # cada overwrite deixa a versao anterior no disco
        lago.escrever(PREFIXO + "/gold", g, mode="overwrite")


def desfazer():
    lago.apagar_prefixo(PREFIXO + "/")


def conferir(aberto_em):
    if not lago.existe(PREFIXO + "/gold"):
        raise Recusa("a tabela do chamado sumiu: abra de novo (make cenario c=s1)")
    r = []
    g = _gold()
    atual = lago.ler(PREFIXO + "/gold")
    n_dw = len(g)
    bate = (len(atual) == n_dw and
            abs(float(atual["faturamento"].astype(float).sum()) - float(g["faturamento"].sum())) < 0.01)
    if not bate:
        r.append((False, "a versao atual nao bate com o painel (%d linhas): liberar espaco nao pode mudar os dados"
                  % n_dw))
        return r
    r.append((True, "os dados da versao atual continuam certos: %d linhas" % n_dw))
    objetos = len(_parquets())
    atuais = lago.arquivos(PREFIXO + "/gold")
    if objetos > atuais:
        r.append((False, "o lago ainda guarda %d arquivos de dados; so %d sao da versao atual: "
                  "libere as versoes antigas (vacuum)" % (objetos, atuais)))
    else:
        r.append((True, "o espaco das versoes antigas foi liberado: de %d reescritas para %d arquivo(s) no disco"
                  % (REESCRITAS, objetos)))
    return r
