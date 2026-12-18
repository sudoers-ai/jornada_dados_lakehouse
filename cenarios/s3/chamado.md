# A consulta por estado varre a tabela inteira

**De:** Sofia, do time de Analytics

> Quase todo relatório nosso filtra a tabela `chamados/s3/pedidos` por UF (vendas
> de SP, de RJ...). Só que ela foi gravada particionada por dia: são 90 pastas,
> cada uma com um arquivo minúsculo, e a consulta por estado acaba abrindo todas.
> Dá para regravar com uma partição que sirva as nossas consultas, sem exagerar
> na quantidade de pastas?

**Está resolvido quando:** a tabela está particionada pela coluna que as consultas usam, sem perder dados.

## Como resolver

1. Rode e veja a partição atual: `make rodar f=chamados/s3.py`
2. Decida a coluna de partição e regrave a tabela no `chamados/s3.py`.
3. Confira: `make conferir c=s3`

Pense no trade-off: partição por dia são 90 pastas (fina demais); nenhuma partição varre tudo; o meio certo é a coluna das consultas.
