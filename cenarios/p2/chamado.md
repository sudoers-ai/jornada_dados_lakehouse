# Entrou lixo na camada limpa

**De:** Livia, do time de Analytics

> A gente usa a camada limpa (`chamados/p2/silver`) como base de tudo, confiando
> que so entra pedido valido. Mas apareceram la pedidos com valor zerado, valor
> negativo e ate um status "estornado" que nem existe no nosso dominio. O script
> que monta a silver a partir da bronze e o `chamados/p2.py`. Da para garantir
> que so pedido valido chegue na camada limpa?

**Esta resolvido quando:** a silver nao tem nenhuma linha fora do contrato e mantem todos os pedidos bons da bronze.

## Como resolver

1. Rode e compare bronze e silver: `make rodar f=chamados/p2.py`
2. Defina o que e um pedido valido e aplique essa regra no `chamados/p2.py`.
3. Confira: `make conferir c=p2`

A bronze guarda o dado como chegou (inclusive o ruim). Quem limpa e a promocao para a silver: nao mexa na bronze.
