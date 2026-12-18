Rode o script: a partição atual é por `dia`. Como há 90 dias, são 90 partições,
cada uma com pouquíssimas linhas, logo arquivos minúsculos. Uma consulta por UF
não consegue "pular" nenhuma pasta, porque o estado está espalhado por todas.
A pergunta: por qual coluna a tabela deveria estar organizada?
