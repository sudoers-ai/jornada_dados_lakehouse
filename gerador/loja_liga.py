# -*- coding: utf-8 -*-
"""Gerador deterministico dos dados da loja da Liga Sudoers (disciplina Lakehouse).

Semente fixa: os MESMOS numeros em qualquer maquina -- e por isso que a
conferencia pode cobrar numeros exatos. So usa a biblioteca padrao, entao
roda igual dentro do container e fora dele.

A loja da Liga vende equipamento de heroi. Todo dia, o sistema transacional
exporta os pedidos daquele dia. Esses arquivos diarios sao a "origem" que o
lago vai ingerir ao longo da trilha.
"""
import datetime
import random

SEMENTE = 42
UFS = ["SP", "RJ", "MG", "RS", "PR", "SC", "BA", "PE", "CE", "DF"]
CATEGORIAS = ["Capas", "Mascaras", "Botas", "Cintos", "Luvas", "Emblemas"]
STATUS = ["pago", "pago", "pago", "pago", "cancelado", "devolvido"]
DIA_ZERO = datetime.date(2026, 7, 1)
DIAS = 90                       # 2026-07-01 .. 2026-09-28
N_HEROIS = 120
N_PRODUTOS = 60


def herois():
    r = random.Random(SEMENTE + 1)
    out = []
    for i in range(1, N_HEROIS + 1):
        out.append({"id_heroi": i, "uf": r.choice(UFS),
                    "dt_cadastro": DIA_ZERO - datetime.timedelta(days=r.randint(30, 400))})
    return out


def produtos():
    r = random.Random(SEMENTE + 2)
    out = []
    for i in range(1, N_PRODUTOS + 1):
        out.append({"id_produto": i, "categoria": CATEGORIAS[(i - 1) % len(CATEGORIAS)],
                    "preco": r.choice([49, 79, 99, 129, 159, 199, 249, 299])})
    return out


def pedidos():
    """Uma linha por pedido, em ordem de data. Campos: id_pedido, dt_pedido,
    id_heroi, id_produto, categoria, qtd, valor, uf, status."""
    r = random.Random(SEMENTE + 3)
    hmap = {h["id_heroi"]: h for h in herois()}
    pmap = {p["id_produto"]: p for p in produtos()}
    out = []
    pid = 0
    for d in range(DIAS):
        dia = DIA_ZERO + datetime.timedelta(days=d)
        n = 80 + d // 6 + r.randint(0, 20)
        for _ in range(n):
            pid += 1
            h = hmap[r.randint(1, N_HEROIS)]
            p = pmap[r.randint(1, N_PRODUTOS)]
            qtd = r.randint(1, 3)
            uf = h["uf"] if r.random() > 0.08 else r.choice(UFS)
            out.append({"id_pedido": pid, "dt_pedido": dia, "id_heroi": h["id_heroi"],
                        "id_produto": p["id_produto"], "categoria": p["categoria"],
                        "qtd": qtd, "valor": p["preco"] * qtd, "uf": uf,
                        "status": r.choice(STATUS)})
    return out
