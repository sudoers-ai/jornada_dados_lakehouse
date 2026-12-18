# A gold nao bate com o painel

**De:** Marina, do time de Analytics

> A carga da noite rodou duas vezes em alguns dias, e agora o painel de
> faturamento esta mostrando numero inflado nesses dias. A gold do chamado esta
> em `chamados/j1/gold`, e o script que a monta e `chamados/j1.py`. Arrume o
> script para o painel voltar a bater com o DW.

**Esta resolvido quando:** a gold do chamado tem o mesmo numero de cada (dia, uf) do painel oficial, sem os dias em dobro.

## Como resolver

1. Rode e veja o resultado: `make rodar f=chamados/j1.py`
2. Corrija o `chamados/j1.py` (no JupyterLab ou no seu editor) e rode de novo.
3. Confira: `make conferir c=j1`

Nao mexa na tabela `chamados/j1/pedidos`: ela chega assim (com os repetidos), e e o seu script que precisa dar conta.
