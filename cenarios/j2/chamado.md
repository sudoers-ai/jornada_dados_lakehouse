# Apaguei metade da tabela sem querer

**De:** Rui, do plantao de dados

> Rodei um `DELETE` errado na gold do chamado (`chamados/j2/gold`) e sumiu
> tudo de SP. O painel ja esta no ar sem SP. Nao recarreguei nada ainda. Da
> para recuperar sem refazer a carga inteira?

**Esta resolvido quando:** a gold do chamado volta ao estado anterior ao DELETE (com SP), batendo com o painel do DW.

## Como resolver

1. Olhe o historico da tabela e ache a versao boa.
2. Ajuste o `chamados/j2.py` com a versao certa e rode: `make rodar f=chamados/j2.py`
3. Confira: `make conferir c=j2`

Nada de recarregar do zero: o Delta guarda cada versao, e a volta e instantanea.
