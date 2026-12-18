# A origem ganhou uma coluna, e a carga parou

**De:** Diego, do time de Engenharia de Dados

> O sistema da loja passou a mandar, em cada pedido, o canal da venda (site, app
> ou loja). Desde então a carga da bronze (`chamados/p1/pedidos`) parou de rodar:
> o script `chamados/p1.py` dá erro na hora de anexar o lote de hoje. O lote de
> hoje está em `chamados/p1/novo_lote`. O painel está sem os pedidos novos.
> Faz a carga voltar a entrar, sem perder o que já estava lá?

**Está resolvido quando:** a bronze tem o lote antigo e o novo juntos, e o lote de hoje entrou com a coluna canal.

## Como resolver

1. Rode e leia a mensagem de erro: `make rodar f=chamados/p1.py`
2. Entenda o que a origem mudou e ajuste o `chamados/p1.py` para o append aceitar.
3. Confira: `make conferir c=p1`

Não apague nem reescreva a bronze do zero: o lote antigo (sem a coluna nova) precisa continuar lá.
