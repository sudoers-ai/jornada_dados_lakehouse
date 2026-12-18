Rode o script: ele conta quantos pedidos ficaram repetidos. O problema e o modo
da escrita: `mode="append"` sempre ACRESCENTA linhas. Como o lote de correcao
traz pedidos que ja existem na tabela, cada um deles passa a ter duas linhas -- a
antiga e a nova.
