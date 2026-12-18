# -*- coding: utf-8 -*-
"""
Chamado j2: recuperar a gold apagada por engano, com viagem no tempo.

    make rodar f=chamados/j2.py

O Delta guarda cada versao. Descubra a versao ANTERIOR ao DELETE e restaure.
Dica: lago.historico("chamados/j2/gold") lista as versoes e as operacoes.
"""
from liga import lago

# >>> SUA VEZ: qual e a versao boa, de ANTES do DELETE? (esta errado de proposito)
versao_boa = 1

lago.dt("chamados/j2/gold").restore(versao_boa)
print("gold restaurada para a versao", versao_boa, "| linhas:", len(lago.ler("chamados/j2/gold")))
