O `lago.escrever(...)` aceita `schema_mode="merge"`, que funde o esquema novo
ao da tabela (as linhas antigas ficam com canal vazio). Troque a linha do append por:

    lago.escrever("chamados/p1/pedidos", novo, mode="append", schema_mode="merge")
