# -*- coding: utf-8 -*-
"""s3: a tabela de pedidos foi particionada por dia (90 particoes, arquivos
   minusculos), mas as consultas sao quase sempre por UF. Com a particao errada,
   a consulta por estado varre as 90 particoes. A decisao e escolher a coluna de
   particao com o melhor trade-off de cardinalidade."""
import pandas as pd

from liga import lago
from liga.banco import sql
from liga.cenarios import Recusa

PREFIXO = "chamados/s3"


def _pedidos():
    p = sql("SELECT id_pedido, dt_pedido, uf, valor, status FROM dw.pedidos ORDER BY id_pedido")
    if p.empty:
        raise Recusa("o DW nao esta carregado. Rode no terminal: make carregar")
    p["dia"] = pd.to_datetime(p["dt_pedido"]).dt.date.astype(str)
    p["valor"] = p["valor"].astype(float)
    return p[["id_pedido", "dia", "uf", "valor", "status"]]


def abrir():
    p = _pedidos()
    lago.escrever(PREFIXO + "/pedidos", p, mode="overwrite", partition_by=["dia"])   # particao ruim p/ consulta por uf


def desfazer():
    lago.apagar_prefixo(PREFIXO + "/")


def conferir(aberto_em):
    if not lago.existe(PREFIXO + "/pedidos"):
        raise Recusa("a tabela do chamado sumiu: abra de novo (make cenario c=s3)")
    r = []
    p = _pedidos()
    t = lago.ler(PREFIXO + "/pedidos")
    if len(t) != len(p):
        r.append((False, "a tabela tem %d linhas; deveria ter %d: reparticionar nao pode perder dados"
                  % (len(t), len(p))))
        return r
    r.append((True, "os dados continuam inteiros: %d linhas" % len(p)))
    cols = list(lago.dt(PREFIXO + "/pedidos").metadata().partition_columns)
    if cols == ["uf"]:
        r.append((True, "a tabela esta particionada por uf (%d particoes): a consulta por estado le so a sua"
                  % t["uf"].nunique()))
    elif cols == ["dia"]:
        r.append((False, "a tabela ainda esta particionada por dia (%d particoes, arquivos minusculos): "
                  "particione pela coluna das consultas" % t["dia"].nunique()))
    elif not cols:
        r.append((False, "a tabela ficou sem particao: a consulta por uf varre a tabela toda"))
    else:
        r.append((False, "particao inesperada (%s): as consultas sao por uf" % ", ".join(cols)))
    return r
