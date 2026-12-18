# A carga da gold reprocessa a noite inteira

**De:** Nando, do time de Engenharia de Dados

> A carga do painel (`chamados/s2/gold`) refaz os 90 dias do zero toda noite, e
> está cada vez mais lenta. Pior: a origem só reexporta a janela recente
> (`chamados/s2/pedidos`), então refazer tudo do zero ainda apaga os dias antigos
> que ela não manda mais. Queremos uma carga incremental, que processe só a
> janela nova e junte ao que já existe. E que aguente rodar duas vezes sem
> estragar nada. Resolve?

**Está resolvido quando:** a gold bate com o painel oficial e rodar a carga duas vezes não muda o resultado.

## Como resolver

1. Rode (o script chama a carga duas vezes de propósito): `make rodar f=chamados/s2.py`
2. Faça a carga incremental e idempotente no `chamados/s2.py`.
3. Confira: `make conferir c=s2`

A gold já tem a parte antiga. A origem (`chamados/s2/pedidos`) só traz a janela recente: não refaça os dias antigos.
