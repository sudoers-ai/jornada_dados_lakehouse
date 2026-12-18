# O armazenamento dobrou, e os dados nao

**De:** Dani, da plataforma de dados

> A conta do armazenamento da gold (`chamados/s1/gold`) nao para de subir, mas a
> quantidade de dados e a mesma de sempre. Fui ver: a tabela e reescrita inteira
> toda carga, e parece que cada reescrita deixa os arquivos da versao anterior la.
> Precisamos recuperar esse espaco. So que tem um porem: perder as versoes antigas
> significa perder a viagem no tempo ate elas. Decide o que fazer e aplica?

**Esta resolvido quando:** os dados da versao atual continuam certos e o espaco das versoes antigas foi liberado.

## Como resolver

1. Rode e veja quantos arquivos de dados estao no disco contra os da versao atual: `make rodar f=chamados/s1.py`
2. Decida quanto historico manter e libere o resto no `chamados/s1.py`.
3. Confira: `make conferir c=s1`

O trade-off e seu: aqui o pedido e recuperar espaco agora. Escolha a retencao sabendo o que se perde (a volta no tempo as versoes liberadas).
