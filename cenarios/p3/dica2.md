O que voce quer e um **upsert**: para o pedido que ja existe, ATUALIZAR; para o
que nao existe, INSERIR. No Delta isso e a operacao `merge`, casando as duas
tabelas pela chave `id_pedido`. Simplesmente apagar e reescrever a tabela
inteira nao vale: a correcao so tem 60 dos pedidos.
