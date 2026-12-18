# -*- coding: utf-8 -*-
"""p2: a promocao de bronze para silver nao aplica o contrato de qualidade, e
   linhas invalidas (valor zerado/negativo, qtd zero, status fora do dominio)
   passaram para a camada limpa."""
import pandas as pd

from liga import lago
from liga.banco import sql
from liga.cenarios import Recusa

PREFIXO = "chamados/p2"
VALIDOS = {"pago", "cancelado", "devolvido"}
RUIM = 900001                     # ids das linhas plantadas (faceis de reconhecer)


def _pedidos():
    p = sql("SELECT id_pedido, dt_pedido, uf, valor, qtd, status FROM dw.pedidos ORDER BY id_pedido")
    if p.empty:
        raise Recusa("o DW nao esta carregado. Rode no terminal: make carregar")
    p["dia"] = pd.to_datetime(p["dt_pedido"]).dt.date.astype(str)
    p["valor"] = p["valor"].astype(float)
    return p[["id_pedido", "dia", "uf", "valor", "qtd", "status"]]


def _ruins():
    base = {"dia": "2026-07-15", "uf": "SP"}
    return pd.DataFrame([
        dict(id_pedido=RUIM + 0, valor=0.0, qtd=1, status="pago", **base),         # valor zerado
        dict(id_pedido=RUIM + 1, valor=-120.0, qtd=1, status="pago", **base),      # valor negativo
        dict(id_pedido=RUIM + 2, valor=99.0, qtd=0, status="pago", **base),        # quantidade zero
        dict(id_pedido=RUIM + 3, valor=150.0, qtd=1, status="estornado", **base),  # status fora do dominio
        dict(id_pedido=RUIM + 4, valor=80.0, qtd=2, status="pendente", **base),    # status fora do dominio
    ])[["id_pedido", "dia", "uf", "valor", "qtd", "status"]]


def abrir():
    bronze = pd.concat([_pedidos(), _ruins()], ignore_index=True)
    lago.escrever(PREFIXO + "/bronze", bronze, mode="overwrite")


def desfazer():
    lago.apagar_prefixo(PREFIXO + "/")


def conferir(aberto_em):
    if not lago.existe(PREFIXO + "/bronze"):
        raise Recusa("a tabela do chamado sumiu: abra de novo (make cenario c=p2)")
    r = []
    if not lago.existe(PREFIXO + "/silver"):
        r.append((False, "ainda nao existe %s/silver: rode o seu script (make rodar f=chamados/p2.py)" % PREFIXO))
        return r
    s = lago.ler(PREFIXO + "/silver")
    viol = s[(s["valor"].astype(float) <= 0) | (s["qtd"].astype(int) <= 0) | (~s["status"].isin(VALIDOS))]
    if len(viol):
        ex = viol.iloc[0]
        r.append((False, "a camada limpa ainda tem %d linha(s) fora do contrato: ex. id %s (valor %s, qtd %s, status %s)"
                  % (len(viol), ex["id_pedido"], ex["valor"], ex["qtd"], ex["status"])))
        return r
    bons = set(_pedidos()["id_pedido"])
    tem = set(s["id_pedido"].astype(int))
    faltam = bons - tem
    if faltam or len(tem) != len(bons):
        r.append((False, "a camada limpa perdeu %d pedido(s) bom(ns): o contrato esta derrubando o que deveria passar"
                  % max(len(faltam), abs(len(tem) - len(bons)))))
        return r
    r.append((True, "a camada limpa passou no contrato: %d pedidos bons, nenhum invalido" % len(bons)))
    return r
