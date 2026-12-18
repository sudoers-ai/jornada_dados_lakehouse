O jeito de "juntar sem duplicar" e um upsert (merge) pela chave da gold, que e
(dia, uf). Para o (dia, uf) que ja existe, atualiza; para o que e novo, insere.
Assim a segunda noite so reescreve as mesmas linhas com os mesmos valores: nada
muda. Isso e ser idempotente. Nao use overwrite: ele apagaria os dias antigos
que nao estao mais na origem.
