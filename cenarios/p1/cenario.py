# -*- coding: utf-8 -*-
"""p1: a origem passou a exportar uma coluna nova (canal), e a carga que faz
   append na tabela bronze parou -- o esquema nao bate mais."""
import pandas as pd

from liga import lago
from liga.banco import sql
from liga.cenarios import Recusa

PREFIXO = "chamados/p1"
CORTE = "2026-08-29"          # ate aqui: o lote antigo (sem canal)


def _pedidos():
    p = sql("SELECT id_pedido, dt_pedido, uf, valor, status FROM dw.pedidos ORDER BY id_pedido")
    if p.empty:
        raise Recusa("o DW nao esta carregado. Rode no terminal: make carregar")
    p["dia"] = pd.to_datetime(p["dt_pedido"]).dt.date.astype(str)
    p["valor"] = p["valor"].astype(float)
    return p[["id_pedido", "dia", "uf", "valor", "status"]]


def _canal(ids):
    return [["site", "app", "loja"][int(i) % 3] for i in ids]


def abrir():
    p = _pedidos()
    antigo = p[p["dia"] <= CORTE].copy()                     # esquema antigo: SEM canal
    novo = p[p["dia"] > CORTE].copy()
    novo["canal"] = _canal(novo["id_pedido"])                # o lote de hoje traz a coluna nova
    lago.escrever(PREFIXO + "/pedidos", antigo, mode="overwrite")
    lago.escrever(PREFIXO + "/novo_lote", novo, mode="overwrite")


def desfazer():
    lago.apagar_prefixo(PREFIXO + "/")


def conferir(aberto_em):
    if not lago.existe(PREFIXO + "/pedidos") or not lago.existe(PREFIXO + "/novo_lote"):
        raise Recusa("as tabelas do chamado sumiram: abra de novo (make cenario c=p1)")
    r = []
    p = _pedidos()
    total, n_novo = len(p), int((p["dia"] > CORTE).sum())
    t = lago.ler(PREFIXO + "/pedidos")
    if "canal" not in t.columns:
        r.append((False, "a coluna canal nao entrou na bronze: o append do novo lote ainda nao foi aplicado"))
        return r
    if len(t) != total:
        r.append((False, "a bronze tem %d linhas; deveria ter %d (o lote antigo mais o novo, inteiros)"
                  % (len(t), total)))
        return r
    com_canal = int(t["canal"].notna().sum())
    if com_canal != n_novo:
        r.append((False, "%d linhas com canal preenchido; o novo lote tem %d: o lote nao entrou inteiro"
                  % (com_canal, n_novo)))
        return r
    r.append((True, "o esquema evoluiu: %d linhas no total, %d do novo lote com a coluna canal, o lote antigo intacto"
              % (total, n_novo)))
    return r
