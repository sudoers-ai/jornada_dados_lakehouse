# -*- coding: utf-8 -*-
"""
Chamado j1: refaz a gold do painel a partir de chamados/j1/pedidos.

    make rodar f=chamados/j1.py

Esta versao sai INFLADA: a carga rodou duas vezes em alguns dias, e o groupby
conta os pedidos repetidos. Arrume para bater com o painel.
"""
from liga import lago

ped = lago.ler("chamados/j1/pedidos")
pagos = ped[ped["status"] == "pago"]
gold = (pagos.groupby(["dia", "uf"])
        .agg(qtd_pedidos=("id_pedido", "count"), faturamento=("valor", "sum")).reset_index())
lago.escrever("chamados/j1/gold", gold, mode="overwrite")
print("gold do chamado gravada:", len(gold), "linhas")
