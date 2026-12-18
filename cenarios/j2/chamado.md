# Apaguei metade da tabela sem querer

**De:** Paulo, da Logística

> Rodei um `DELETE` errado na gold do chamado (`chamados/j2/gold`) e sumiu
> tudo de SP. O painel já está no ar sem SP. Não recarreguei nada ainda. Dá
> para recuperar sem refazer a carga inteira?

**Está resolvido quando:** a gold do chamado volta ao estado anterior ao DELETE (com SP), batendo com o painel do DW.

## Como resolver

1. Olhe o histórico da tabela e ache a versão boa.
2. Ajuste o `chamados/j2.py` com a versão certa e rode: `make rodar f=chamados/j2.py`
3. Confira: `make conferir c=j2`

Nada de recarregar do zero: o Delta guarda cada versão, e a volta é instantânea.

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [A importância do versionamento de dados](https://www.youtube.com/shorts/kWVAAT_fgEs) — corte rápido
<!-- videos:fim -->
