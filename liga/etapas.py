# -*- coding: utf-8 -*-
"""A trilha: numero da etapa, nome e a pasta do roteiro."""

ETAPAS = [
    (1,  "O pantano",                 "01_o_pantano"),
    (2,  "A tabela com ACID",         "02_a_tabela_com_acid"),
    (3,  "Bronze e silver",           "03_bronze_e_silver"),
    (4,  "Esquema que muda",          "04_esquema_que_muda"),
    (5,  "Gold",                      "05_gold"),
    (6,  "Carga incremental",         "06_carga_incremental"),
    (7,  "Voltar no tempo",           "07_voltar_no_tempo"),
    (8,  "Custo e desempenho",        "08_custo_e_desempenho"),
    (9,  "Catalogo e documentos",     "09_catalogo_e_documentos"),
    (10, "O desenho",                 "10_o_desenho"),
]

NOME = {n: nome for n, nome, _ in ETAPAS}
PASTA = {n: pasta for n, _, pasta in ETAPAS}
ULTIMA = max(NOME)


def pasta(n):
    return "trilha/%s" % PASTA[n]


def notebook(n):
    return "notebooks/%s.ipynb" % PASTA[n]
