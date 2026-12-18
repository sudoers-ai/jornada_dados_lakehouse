# -*- coding: utf-8 -*-
"""j1: a carga da gold rodou duas vezes em alguns dias, e o painel saiu inflado."""
import pandas as pd

from liga import lago
from liga.banco import sql
from liga.cenarios import Recusa

PREFIXO = "chamados/j1"


def _pedidos_com_dups():
    ped = sql("SELECT id_pedido, dt_pedido, uf, valor, status FROM dw.pedidos ORDER BY id_pedido")
    ped["dia"] = pd.to_datetime(ped["dt_pedido"]).dt.date.astype(str)
    ped = ped[["id_pedido", "dia", "uf", "valor", "status"]]
    dias = sorted(ped["dia"].unique())
    dobrados = ped[ped["dia"].isin(dias[10:13])]          # 3 dias vieram em dobro
    return pd.concat([ped, dobrados], ignore_index=True)


def abrir():
    if not int(sql("SELECT count(*) AS n FROM dw.faturamento_dia")["n"][0]):
        raise Recusa("o DW nao esta carregado. Rode no terminal: make carregar")
    lago.escrever(PREFIXO + "/pedidos", _pedidos_com_dups(), mode="overwrite")


def desfazer():
    lago.apagar_prefixo(PREFIXO + "/")


def _esperado():
    ped = lago.ler(PREFIXO + "/pedidos").drop_duplicates("id_pedido")
    pagos = ped[ped["status"] == "pago"]
    return (pagos.groupby(["dia", "uf"])
            .agg(qtd_pedidos=("id_pedido", "count"), faturamento=("valor", "sum")).reset_index())


def conferir(aberto_em):
    if not lago.existe(PREFIXO + "/pedidos"):
        raise Recusa("a tabela do chamado sumiu: abra de novo (make cenario c=j1)")
    r = []
    if not lago.existe(PREFIXO + "/gold"):
        r.append((False, "ainda nao existe %s/gold: rode o seu script (make rodar f=chamados/j1.py)" % PREFIXO))
        return r
    aluno = lago.ler(PREFIXO + "/gold")
    esp = _esperado()
    if not {"dia", "uf", "qtd_pedidos", "faturamento"} <= set(aluno.columns):
        r.append((False, "a gold do chamado precisa das colunas dia, uf, qtd_pedidos e faturamento"))
        return r
    a = aluno[["dia", "uf", "qtd_pedidos", "faturamento"]].copy()
    a["qtd_pedidos"] = a["qtd_pedidos"].astype(int)
    a["faturamento"] = a["faturamento"].astype(float).round(2)
    esp["faturamento"] = esp["faturamento"].astype(float).round(2)
    j = a.merge(esp, on=["dia", "uf"], suffixes=("_s", "_e"), how="outer", indicator=True)
    chaves = (j["_merge"] != "both").sum()
    dif = j[(j["qtd_pedidos_s"] != j["qtd_pedidos_e"]) |
            ((j["faturamento_s"] - j["faturamento_e"]).abs() > 0.01)]
    if chaves or len(dif):
        ex = (dif if len(dif) else j).iloc[0]
        r.append((False, "a gold do chamado nao bate com o painel: veja dia %s uf %s"
                  % (ex["dia"], ex["uf"])))
    else:
        r.append((True, "a gold do chamado bate com o painel: %d linhas, sem dias em dobro" % len(esp)))
    return r
