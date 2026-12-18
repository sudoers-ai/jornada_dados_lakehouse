# -*- coding: utf-8 -*-
"""
Chamado p2: promover a bronze para a camada limpa (silver).

    make rodar f=chamados/p2.py

Esta versao copia a bronze inteira para a silver, sem olhar nada. Por isso o
lixo que chegou na bronze foi parar na camada limpa. Aplique o contrato de
qualidade ANTES de gravar a silver.
"""
from liga import lago

bronze = lago.ler("chamados/p2/bronze")

# >>> SUA VEZ: aplique o contrato (o que e um pedido valido?) antes de promover.
silver = bronze

lago.escrever("chamados/p2/silver", silver, mode="overwrite")
print("silver gravada:", len(silver), "linhas")
