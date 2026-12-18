# O pedido corrigido virou dois no lago

**De:** Caio, do plantao de dados

> O sistema da loja corrigiu o status de uns 60 pedidos (coisas que tinham sido
> marcadas erradas) e reexportou so esses, no lote `chamados/p3/correcao`. Rodei
> a carga (`chamados/p3.py`) e agora esses pedidos aparecem DUAS vezes na tabela
> `chamados/p3/pedidos`: a versao velha e a corrigida. O relatorio ficou doido.
> Como aplicar a correcao sem duplicar?

**Esta resolvido quando:** cada pedido aparece uma vez so, e os corrigidos estao com o status novo.

## Como resolver

1. Rode e veja os repetidos: `make rodar f=chamados/p3.py`
2. Troque o append por um upsert (merge) por `id_pedido` no `chamados/p3.py`.
3. Confira: `make conferir c=p3`

A correcao traz so os pedidos que mudaram. Os outros ja estao certos na tabela: nao recarregue tudo.
