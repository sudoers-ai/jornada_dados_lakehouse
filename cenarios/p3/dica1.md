Rode o script: ele conta quantos pedidos ficaram repetidos. O problema é o modo
da escrita: `mode="append"` sempre ACRESCENTA linhas. Como o lote de correção
traz pedidos que já existem na tabela, cada um deles passa a ter duas linhas -- a
antiga e a nova.
