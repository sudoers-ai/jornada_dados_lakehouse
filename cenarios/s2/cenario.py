# -*- coding: utf-8 -*-
"""s2: a gold do painel e refeita do zero toda noite, reprocessando 90 dias. A
   origem so reexporta a janela recente. Fazer tudo de novo e lento e, pior,
   perde os dias antigos que a origem nao manda mais. A carga tem que ser
   incremental e idempotente (rodar duas vezes nao pode mudar o resultado)."""
import pandas as pd

from liga import lago
from liga.banco import sql
from liga.cenarios import Recusa

PREFIXO = "chamados/s2"
CORTE = "2026-08-29"              # ate aqui: ja esta na gold; a origem nao reexporta


def _pedidos():
    p = sql("SELECT id_pedido, dt_pedido, uf, valor, status FROM dw.pedidos ORDER BY id_pedido")
    if p.empty:
        raise Recusa("o DW nao esta carregado. Rode no terminal: make carregar")
    p["dia"] = pd.to_datetime(p["dt_pedido"]).dt.date.astype(str)
    p["valor"] = p["valor"].astype(float)
    return p[["id_pedido", "dia", "uf", "valor", "status"]]


def _gold(ped):
    pagos = ped[ped["status"] == "pago"]
    return (pagos.groupby(["dia", "uf"])
            .agg(qtd_pedidos=("id_pedido", "count"), faturamento=("valor", "sum")).reset_index())


def abrir():
    p = _pedidos()
    antigos = p[p["dia"] <= CORTE]
    lago.escrever(PREFIXO + "/gold", _gold(antigos), mode="overwrite")       # gold ja tem a parte antiga
    novos = p[p["dia"] > CORTE]
    lago.escrever(PREFIXO + "/pedidos", novos, mode="overwrite")             # bronze: SO a janela reexportada


def desfazer():
    lago.apagar_prefixo(PREFIXO + "/")


def conferir(aberto_em):
    if not lago.existe(PREFIXO + "/gold"):
        raise Recusa("a tabela do chamado sumiu: abra de novo (make cenario c=s2)")
    r = []
    oficial = _gold(_pedidos()).sort_values(["dia", "uf"]).reset_index(drop=True)
    g = lago.ler(PREFIXO + "/gold")
    if g["dia"].astype(str).str.cat(g["uf"], sep="|").duplicated().any():
        r.append((False, "a gold tem (dia, uf) repetido: a carga anexou em vez de casar (nao e idempotente)"))
        return r
    g = g.sort_values(["dia", "uf"]).reset_index(drop=True)
    if len(g) != len(oficial):
        r.append((False, "a gold tem %d linhas; o painel tem %d: ou perdeu a parte antiga ou duplicou a nova"
                  % (len(g), len(oficial))))
        return r
    j = g.merge(oficial, on=["dia", "uf"], suffixes=("_s", "_o"), how="outer", indicator=True)
    ruim = j[(j["_merge"] != "both") |
             (j["qtd_pedidos_s"] != j["qtd_pedidos_o"]) |
             ((j["faturamento_s"].astype(float) - j["faturamento_o"].astype(float)).abs() > 0.01)]
    if len(ruim):
        ex = ruim.iloc[0]
        r.append((False, "a gold nao bate com o painel: veja dia %s uf %s" % (ex["dia"], ex["uf"])))
        return r
    r.append((True, "a gold bate com o painel (%d linhas) e rodar duas vezes nao muda nada: carga incremental e idempotente"
              % len(oficial)))
    return r
