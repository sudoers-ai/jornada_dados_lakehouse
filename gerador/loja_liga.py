# -*- coding: utf-8 -*-
"""Fonte da loja da Liga Sudoers (disciplina Lakehouse) -- a extensao do curso.

Esta disciplina NAO gera dados proprios. Ela LE o MOMENTO da Liga
(v1-padrao-2026-09), que o banco carrega na primeira subida (schema liga, o
universo inteiro do gerador canonico, semente 42), e recorta os ULTIMOS 90
dias de pedidos como a "origem" que o sistema transacional exporta -- os
arquivos diarios que o lago vai ingerir ao longo da trilha.

E a extensao "arquivos diarios" do curso sobre o momento:

  * so LE o momento (nunca altera uma linha dele);
  * recorta os ultimos 90 dias (01/09/2026 para tras);
  * acrescenta o que e do curso -- um STATUS de pagamento por pedido, que o
    momento nao tem -- de forma deterministica, com semente propria derivada
    de 42 e do nome "lakehouse". Assim o painel (gold = so pagos) tem sentido.

Como os dados vem do momento congelado e a atribuicao do status e
deterministica, a conferencia pode cobrar numeros exatos: os mesmos em
qualquer maquina.
"""
import datetime
import random

from liga.banco import sql

SEMENTE = 42
# recorte: os ultimos 90 dias do momento v1-padrao-2026-09 ("hoje" = 01/09/2026)
DIAS = 90
DIA_FIM = datetime.date(2026, 9, 1)
DIA_ZERO = DIA_FIM - datetime.timedelta(days=DIAS - 1)   # 2026-06-04

# o status de pagamento e do curso (o momento nao o tem): 4/6 pago, 1 cancelado,
# 1 devolvido -- a gold do painel conta so os pagos.
STATUS = ["pago", "pago", "pago", "pago", "cancelado", "devolvido"]

# semente propria da extensao: derivada de 42 e do nome do curso (determinismo
# total, sem depender da aleatoriedade de hash do Python).
SEMENTE_EXT = SEMENTE + sum(ord(c) for c in "lakehouse")

# UFs e categorias vem do momento (informativo; a fonte os traz por pedido).
UFS = ("SP", "RJ", "MG")
CATEGORIAS = ("Eletronicos", "Vestuario", "Livros", "Alimentos", "Moveis",
              "Informatica", "Beleza", "Esportes", "Brinquedos", "Ferramentas",
              "Automotivo", "Pet")

_CACHE = None


def herois():
    """Os clientes da loja (as pessoas do momento)."""
    df = sql("SELECT id AS id_heroi, uf FROM liga.pessoas ORDER BY id")
    return df.to_dict("records")


def produtos():
    """Os produtos do catalogo (do momento)."""
    df = sql("SELECT id AS id_produto, categoria, valor_unit AS preco "
             "FROM liga.produtos ORDER BY id")
    return df.to_dict("records")


def pedidos():
    """Uma linha por pedido, em ordem de id, dos ultimos 90 dias do momento.

    Campos: id_pedido, dt_pedido, id_heroi, id_produto, categoria, qtd, valor,
    uf, status. O valor e o total do pedido (o mesmo do momento); categoria,
    id_produto e qtd vem do item principal (o de maior valor) do pedido; o
    status e atribuido pela extensao do curso, de forma deterministica."""
    global _CACHE
    if _CACHE is not None:
        return [dict(p) for p in _CACHE]

    ped = sql(
        "SELECT p.id AS id_pedido, p.dt_venda::date AS dt_pedido, "
        "       p.id_pessoa AS id_heroi, p.valor_total AS valor, p.uf AS uf "
        "  FROM liga.pedidos p "
        " WHERE p.dt_venda::date >= :desde AND p.dt_venda::date <= :ate "
        " ORDER BY p.id",
        desde=DIA_ZERO, ate=DIA_FIM)

    itens = sql(
        "SELECT id_pedido, id_produto, categoria, qtde, valor_total "
        "  FROM liga.itens_pedidos "
        " ORDER BY id_pedido, valor_total DESC, id_produto")
    principal, qtd_total = {}, {}
    for row in itens.itertuples(index=False):
        ip = int(row.id_pedido)
        qtd_total[ip] = qtd_total.get(ip, 0) + int(row.qtde)
        if ip not in principal:
            principal[ip] = (int(row.id_produto), str(row.categoria))

    rnd = random.Random(SEMENTE_EXT)
    linhas = []
    for row in ped.itertuples(index=False):
        ip = int(row.id_pedido)
        prod, cat = principal.get(ip, (0, "Outros"))
        linhas.append({
            "id_pedido": ip,
            "dt_pedido": row.dt_pedido,
            "id_heroi": int(row.id_heroi),
            "id_produto": prod,
            "categoria": cat,
            "qtd": qtd_total.get(ip, 1),
            "valor": float(row.valor),
            "uf": str(row.uf),
            "status": rnd.choice(STATUS),
        })
    _CACHE = linhas
    return [dict(p) for p in linhas]
