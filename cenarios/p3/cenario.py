# -*- coding: utf-8 -*-
"""p3: a origem corrigiu o status de alguns pedidos e reexportou so eles. A carga
   ANEXA o lote de correcao em vez de aplicar um upsert, entao o lago fica com o
   pedido repetido -- a versao antiga e a corrigida."""
import pandas as pd

from liga import lago
from liga.banco import sql
from liga.cenarios import Recusa

PREFIXO = "chamados/p3"
N_CORRIGIDOS = 60
TROCA = {"pago": "cancelado", "cancelado": "pago", "devolvido": "pago"}


def _pedidos():
    p = sql("SELECT id_pedido, dt_pedido, uf, valor, status FROM dw.pedidos ORDER BY id_pedido")
    if p.empty:
        raise Recusa("o DW nao esta carregado. Rode no terminal: make carregar")
    p["dia"] = pd.to_datetime(p["dt_pedido"]).dt.date.astype(str)
    p["valor"] = p["valor"].astype(float)
    return p[["id_pedido", "dia", "uf", "valor", "status"]]


def _alvos(p):
    return p.sort_values("id_pedido")["id_pedido"].tail(N_CORRIGIDOS).tolist()


def abrir():
    p = _pedidos()
    alvos = _alvos(p)
    antiga = p.copy()                                        # o que esta no lago: status desatualizado
    mask = antiga["id_pedido"].isin(alvos)
    antiga.loc[mask, "status"] = antiga.loc[mask, "status"].map(TROCA)
    lago.escrever(PREFIXO + "/pedidos", antiga, mode="overwrite")
    correcao = p[p["id_pedido"].isin(alvos)].copy()          # o lote reexportado, ja certo
    lago.escrever(PREFIXO + "/correcao", correcao, mode="overwrite")


def desfazer():
    lago.apagar_prefixo(PREFIXO + "/")


def conferir(aberto_em):
    if not lago.existe(PREFIXO + "/pedidos"):
        raise Recusa("a tabela do chamado sumiu: abra de novo (make cenario c=p3)")
    r = []
    p = _pedidos()
    t = lago.ler(PREFIXO + "/pedidos")
    if t["id_pedido"].duplicated().any():
        rep = int(t["id_pedido"].duplicated().sum())
        r.append((False, "ha %d pedido(s) repetido(s): o lote de correcao foi anexado, nao aplicado (falta o upsert)"
                  % rep))
        return r
    if len(t) != len(p):
        r.append((False, "a tabela tem %d linhas; deveria ter %d: a correcao mexeu no numero de pedidos"
                  % (len(t), len(p))))
        return r
    cert = p.set_index("id_pedido")["status"]
    tem = t.set_index("id_pedido")["status"]
    dif = [i for i in cert.index if tem.get(i) != cert[i]]
    if dif:
        r.append((False, "o pedido %s ainda esta com o status antigo: a correcao nao chegou a ele" % dif[0]))
        return r
    r.append((True, "cada pedido tem uma linha so, com o status atualizado: %d pedidos, %d corrigidos por upsert"
              % (len(p), N_CORRIGIDOS)))
    return r
