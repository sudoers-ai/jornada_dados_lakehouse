# O relatório ficou lento: arquivos demais

**De:** Bia, do time de Analytics

> O relatório que lê a gold do chamado (`chamados/j3/gold`) está lento. Fui
> ver e a tabela tem dezenas de arquivos pequenos, um por dia. Dá para juntar
> esses arquivos sem mudar os números?

**Está resolvido quando:** a gold do chamado tem poucos arquivos (12 ou menos) e os números continuam os mesmos do painel.

## Como resolver

1. Rode e veja quantos arquivos há: `make rodar f=chamados/j3.py`
2. Faça o `chamados/j3.py` compactar a tabela e rode de novo.
3. Confira: `make conferir c=j3`

Compactar junta arquivos pequenos em poucos grandes: os dados não mudam, só a forma de guardar.
