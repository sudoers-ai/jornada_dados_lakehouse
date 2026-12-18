A boa partição é a coluna que aparece no filtro das consultas. Aqui é a `uf`.
São 10 estados, então 10 partições: a consulta por SP abre só a pasta de SP e
ignora as outras nove. Cuidado com os extremos: particionar por dia (90) faz
arquivos minúsculos; não particionar faz a consulta varrer tudo. O meio é a uf.
