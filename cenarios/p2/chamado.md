# Entrou lixo na camada limpa

**De:** Lívia, do time de Analytics

> A gente usa a camada limpa (`chamados/p2/silver`) como base de tudo, confiando
> que só entra pedido válido. Mas apareceram lá pedidos com valor zerado, valor
> negativo e até um status "estornado" que nem existe no nosso domínio. O script
> que monta a silver a partir da bronze é o `chamados/p2.py`. Dá para garantir
> que só pedido válido chegue na camada limpa?

**Está resolvido quando:** a silver não tem nenhuma linha fora do contrato e mantém todos os pedidos bons da bronze.

## Como resolver

1. Rode e compare bronze e silver: `make rodar f=chamados/p2.py`
2. Defina o que é um pedido válido e aplique essa regra no `chamados/p2.py`.
3. Confira: `make conferir c=p2`

A bronze guarda o dado como chegou (inclusive o ruim). Quem limpa é a promoção para a silver: não mexa na bronze.
