# -*- coding: utf-8 -*-
"""j2: um DELETE errado apagou um estado inteiro da gold; recuperar com time travel."""
from liga import lago
from liga.banco import sql
from liga.cenarios import Recusa

PREFIXO = "chamados/j2"


def abrir():
    g = sql("SELECT dia, uf, qtd_pedidos, faturamento FROM dw.faturamento_dia")
    if g.empty:
        raise Recusa("o DW nao esta carregado. Rode no terminal: make carregar")
    g["dia"] = g["dia"].astype(str)
    lago.escrever(PREFIXO + "/gold", g, mode="overwrite")     # versao 0: a gold certa
    lago.dt(PREFIXO + "/gold").delete("uf = 'SP'")            # versao 1: o DELETE errado


def desfazer():
    lago.apagar_prefixo(PREFIXO + "/")


def conferir(aberto_em):
    if not lago.existe(PREFIXO + "/gold"):
        raise Recusa("a tabela do chamado sumiu: abra de novo (make cenario c=j2)")
    r = []
    aluno = lago.ler(PREFIXO + "/gold")
    dwg = sql("SELECT count(*) AS n, coalesce(sum(qtd_pedidos),0) AS q FROM dw.faturamento_dia")
    n_dw, q_dw = int(dwg["n"][0]), int(dwg["q"][0])
    tem_sp = (aluno["uf"] == "SP").any()
    if not tem_sp:
        r.append((False, "a gold ainda esta sem SP: o DELETE errado nao foi desfeito (use a viagem no tempo)"))
        return r
    if len(aluno) != n_dw or int(aluno["qtd_pedidos"].sum()) != q_dw:
        r.append((False, "a gold tem %d linhas; o painel do DW tem %d: ainda nao voltou ao estado certo"
                  % (len(aluno), n_dw)))
    else:
        r.append((True, "a gold voltou ao estado certo: %d linhas, SP de volta (recuperada por time travel)" % n_dw))
    return r
