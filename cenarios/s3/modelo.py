# -*- coding: utf-8 -*-
"""
Chamado s3: a tabela chamados/s3/pedidos esta particionada pela coluna errada.

    make rodar f=chamados/s3.py

Hoje ela esta particionada por dia (90 particoes, arquivos minusculos), mas as
consultas sao quase sempre por UF. Decida a coluna de particao e regrave a tabela.
Trocar a particao obriga a reescrever a tabela do zero: o Delta nao muda a
particao no lugar. Pense no trade-off: particao fina demais (dia) faz arquivos
minusculos; grossa demais (nenhuma) varre tudo.
"""
from liga import lago

det = lago.ler("chamados/s3/pedidos")
cols = lago.dt("chamados/s3/pedidos").metadata().partition_columns
print("particao atual:", cols or "nenhuma")

# >>> SUA VEZ: escolha a coluna de particao para as consultas por UF.
lago.apagar_prefixo("chamados/s3/pedidos/")          # reescreve do zero (so assim a particao muda)
lago.escrever("chamados/s3/pedidos", det, mode="overwrite", partition_by=["dia"])

print("particao agora:", lago.dt("chamados/s3/pedidos").metadata().partition_columns)
