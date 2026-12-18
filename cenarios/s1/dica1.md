Rode o script. Ele mostra dois números: quantos arquivos `.parquet` estão no
disco e quantos a versão atual de fato usa. Eles estão bem diferentes. Cada
`overwrite` escreveu arquivos novos e marcou os antigos como removidos, mas os
arquivos antigos continuam ocupando espaço até alguém limpar.
