# O relatorio ficou lento: arquivos demais

**De:** Bia, do time de Analytics

> O relatorio que le a gold do chamado (`chamados/j3/gold`) esta lento. Fui
> ver e a tabela tem dezenas de arquivos pequenos, um por dia. Da para juntar
> esses arquivos sem mudar os numeros?

**Esta resolvido quando:** a gold do chamado tem poucos arquivos (12 ou menos) e os numeros continuam os mesmos do painel.

## Como resolver

1. Rode e veja quantos arquivos ha: `make rodar f=chamados/j3.py`
2. Faca o `chamados/j3.py` compactar a tabela e rode de novo.
3. Confira: `make conferir c=j3`

Compactar junta arquivos pequenos em poucos grandes: os dados nao mudam, so a forma de guardar.
