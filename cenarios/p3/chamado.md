# O pedido corrigido virou dois no lago

**De:** Diego, do plantão de dados

> O sistema da loja corrigiu o status de uns 60 pedidos (coisas que tinham sido
> marcadas erradas) e reexportou só esses, no lote `chamados/p3/correcao`. Rodei
> a carga (`chamados/p3.py`) e agora esses pedidos aparecem DUAS vezes na tabela
> `chamados/p3/pedidos`: a versão velha e a corrigida. O relatório ficou doido.
> Como aplicar a correção sem duplicar?

**Está resolvido quando:** cada pedido aparece uma vez só, e os corrigidos estão com o status novo.

## Como resolver

1. Rode e veja os repetidos: `make rodar f=chamados/p3.py`
2. Troque o append por um upsert (merge) por `id_pedido` no `chamados/p3.py`.
3. Confira: `make conferir c=p3`

A correção traz só os pedidos que mudaram. Os outros já estão certos na tabela: não recarregue tudo.
