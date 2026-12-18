# A consulta por estado varre a tabela inteira

**De:** Sofia, do time de Analytics

> Quase todo relatorio nosso filtra a tabela `chamados/s3/pedidos` por UF (vendas
> de SP, de RJ...). So que ela foi gravada particionada por dia: sao 90 pastas,
> cada uma com um arquivo minusculo, e a consulta por estado acaba abrindo todas.
> Da para regravar com uma particao que sirva as nossas consultas, sem exagerar
> na quantidade de pastas?

**Esta resolvido quando:** a tabela esta particionada pela coluna que as consultas usam, sem perder dados.

## Como resolver

1. Rode e veja a particao atual: `make rodar f=chamados/s3.py`
2. Decida a coluna de particao e regrave a tabela no `chamados/s3.py`.
3. Confira: `make conferir c=s3`

Pense no trade-off: particao por dia sao 90 pastas (fina demais); nenhuma particao varre tudo; o meio certo e a coluna das consultas.
