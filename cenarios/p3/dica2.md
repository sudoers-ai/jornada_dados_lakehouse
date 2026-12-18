O que você quer é um **upsert**: para o pedido que já existe, ATUALIZAR; para o
que não existe, INSERIR. No Delta isso é a operação `merge`, casando as duas
tabelas pela chave `id_pedido`. Simplesmente apagar e reescrever a tabela
inteira não vale: a correção só tem 60 dos pedidos.
