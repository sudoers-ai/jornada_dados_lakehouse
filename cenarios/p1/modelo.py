# -*- coding: utf-8 -*-
"""
Chamado p1: anexar (append) o lote de hoje na bronze chamados/p1/pedidos.

    make rodar f=chamados/p1.py

Esta versao QUEBRA: o lote de hoje (chamados/p1/novo_lote) traz uma coluna que
a bronze ainda nao tem, e o append recusa porque o esquema nao bate. Descubra
pela mensagem de erro o que mudou e faca o append aceitar o esquema novo.
"""
from liga import lago

novo = lago.ler("chamados/p1/novo_lote")
antes = len(lago.ler("chamados/p1/pedidos"))

# >>> SUA VEZ: este append esta como veio e quebra. Faca ele aceitar a coluna nova.
lago.escrever("chamados/p1/pedidos", novo, mode="append")

print("bronze: de", antes, "para", len(lago.ler("chamados/p1/pedidos")), "linhas")
