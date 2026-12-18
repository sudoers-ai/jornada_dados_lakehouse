# -*- coding: utf-8 -*-
"""
Chamado j3: compactar a gold do relatorio (muitos arquivos pequenos).

    make rodar f=chamados/j3.py

Hoje este script so mede e nao compacta nada. Faca ele compactar a tabela.
Dica: lago.arquivos("chamados/j3/gold") conta os arquivos.
"""
from liga import lago

antes = lago.arquivos("chamados/j3/gold")
print("arquivos agora:", antes)

# >>> SUA VEZ: compacte a tabela chamados/j3/gold aqui

print("arquivos depois:", lago.arquivos("chamados/j3/gold"))
