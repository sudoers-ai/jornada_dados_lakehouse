# O armazenamento dobrou, e os dados não

**De:** Mariana, da plataforma de dados

> A conta do armazenamento da gold (`chamados/s1/gold`) não para de subir, mas a
> quantidade de dados é a mesma de sempre. Fui ver: a tabela é reescrita inteira
> toda carga, e parece que cada reescrita deixa os arquivos da versão anterior lá.
> Precisamos recuperar esse espaço. Só que tem um porém: perder as versões antigas
> significa perder a viagem no tempo até elas. Decide o que fazer e aplica?

**Está resolvido quando:** os dados da versão atual continuam certos e o espaço das versões antigas foi liberado.

## Como resolver

1. Rode e veja quantos arquivos de dados estão no disco contra os da versão atual: `make rodar f=chamados/s1.py`
2. Decida quanto histórico manter e libere o resto no `chamados/s1.py`.
3. Confira: `make conferir c=s1`

O trade-off é seu: aqui o pedido é recuperar espaço agora. Escolha a retenção sabendo o que se perde (a volta no tempo às versões liberadas).
