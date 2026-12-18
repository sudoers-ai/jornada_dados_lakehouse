# A gold não bate com o painel

**De:** Marina, do time de Analytics

> A carga da noite rodou duas vezes em alguns dias, e agora o painel de
> faturamento está mostrando número inflado nesses dias. A gold do chamado está
> em `chamados/j1/gold`, e o script que a monta é `chamados/j1.py`. Arrume o
> script para o painel voltar a bater com o DW.

**Está resolvido quando:** a gold do chamado tem o mesmo número de cada (dia, uf) do painel oficial, sem os dias em dobro.

## Como resolver

1. Rode e veja o resultado: `make rodar f=chamados/j1.py`
2. Corrija o `chamados/j1.py` (no JupyterLab ou no seu editor) e rode de novo.
3. Confira: `make conferir c=j1`

Não mexa na tabela `chamados/j1/pedidos`: ela chega assim (com os repetidos), e é o seu script que precisa dar conta.
