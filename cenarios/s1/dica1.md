Rode o script. Ele mostra dois numeros: quantos arquivos `.parquet` estao no
disco e quantos a versao atual de fato usa. Eles estao bem diferentes. Cada
`overwrite` escreveu arquivos novos e marcou os antigos como removidos, mas os
arquivos antigos continuam ocupando espaco ate alguem limpar.
