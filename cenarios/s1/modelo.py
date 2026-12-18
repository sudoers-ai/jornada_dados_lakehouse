# -*- coding: utf-8 -*-
"""
Chamado s1: o armazenamento da gold chamados/s1/gold dobrou, e os dados nao.

    make rodar f=chamados/s1.py

A tabela foi reescrita varias vezes, e os arquivos das versoes antigas continuam
ocupando espaco. Decida quanto historico manter e libere o resto. Lembre do
trade-off: liberar as versoes antigas recupera espaco, mas voce perde a viagem
no tempo ate elas.
"""
from liga import lago

dt = lago.dt("chamados/s1/gold")
no_disco = len([k for k in lago.listar("chamados/s1/gold") if k.endswith(".parquet")])
print("arquivos de dados no disco:", no_disco, "| versao atual usa:", lago.arquivos("chamados/s1/gold"))

# >>> SUA VEZ: libere o espaco das versoes antigas (decida a retencao).

print("depois, no disco:", len([k for k in lago.listar("chamados/s1/gold") if k.endswith(".parquet")]))
