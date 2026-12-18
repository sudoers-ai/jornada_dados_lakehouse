O jeito de "juntar sem duplicar" é um upsert (merge) pela chave da gold, que é
(dia, uf). Para o (dia, uf) que já existe, atualiza; para o que é novo, insere.
Assim a segunda noite só reescreve as mesmas linhas com os mesmos valores: nada
muda. Isso é ser idempotente. Não use overwrite: ele apagaria os dias antigos
que não estão mais na origem.
