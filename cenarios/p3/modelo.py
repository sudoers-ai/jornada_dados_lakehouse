# -*- coding: utf-8 -*-
"""
Chamado p3: aplicar o lote de correcao (chamados/p3/correcao) na tabela
chamados/p3/pedidos.

    make rodar f=chamados/p3.py

Esta versao ANEXA a correcao, e por isso o pedido corrigido fica repetido (a
linha antiga e a nova). O certo e ATUALIZAR o pedido que ja existe e inserir o
que for novo: um upsert pela chave id_pedido.
"""
from liga import lago

correcao = lago.ler("chamados/p3/correcao")

# >>> SUA VEZ: em vez de anexar, aplique um upsert (merge) por id_pedido.
lago.escrever("chamados/p3/pedidos", correcao, mode="append")

t = lago.ler("chamados/p3/pedidos")
print("linhas:", len(t), "| pedidos repetidos:", int(t["id_pedido"].duplicated().sum()))
