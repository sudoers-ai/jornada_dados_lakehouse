# -*- coding: utf-8 -*-
"""
Chamado s2: a carga da gold chamados/s2/gold roda toda noite.

    make rodar f=chamados/s2.py

A gold ja tem a parte antiga. A origem so reexporta a janela recente, em
chamados/s2/pedidos. Para medir o trade-off, este script chama a carga DUAS
vezes (duas noites). A carga precisa ser incremental (so a janela nova) e
idempotente: rodar de novo nao pode duplicar nem mudar o resultado.
"""
from liga import lago


def carga_noturna():
    novos = lago.ler("chamados/s2/pedidos")
    pagos = novos[novos["status"] == "pago"]
    g = (pagos.groupby(["dia", "uf"])
         .agg(qtd_pedidos=("id_pedido", "count"), faturamento=("valor", "sum")).reset_index())

    # >>> SUA VEZ: junte g a gold que ja existe, sem refazer tudo e sem duplicar.
    lago.escrever("chamados/s2/gold", g, mode="append")


carga_noturna()
carga_noturna()
print("gold:", len(lago.ler("chamados/s2/gold")), "linhas")
