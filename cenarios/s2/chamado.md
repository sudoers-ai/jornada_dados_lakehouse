# A carga da gold reprocessa a noite inteira

**De:** Nando, do time de Engenharia de Dados

> A carga do painel (`chamados/s2/gold`) refaz os 90 dias do zero toda noite, e
> esta cada vez mais lenta. Pior: a origem so reexporta a janela recente
> (`chamados/s2/pedidos`), entao refazer tudo do zero ainda apaga os dias antigos
> que ela nao manda mais. Queremos uma carga incremental, que processe so a
> janela nova e junte ao que ja existe. E que aguente rodar duas vezes sem
> estragar nada. Resolve?

**Esta resolvido quando:** a gold bate com o painel oficial e rodar a carga duas vezes nao muda o resultado.

## Como resolver

1. Rode (o script chama a carga duas vezes de proposito): `make rodar f=chamados/s2.py`
2. Faca a carga incremental e idempotente no `chamados/s2.py`.
3. Confira: `make conferir c=s2`

A gold ja tem a parte antiga. A origem (`chamados/s2/pedidos`) so traz a janela recente: nao refaca os dias antigos.
