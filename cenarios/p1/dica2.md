A origem acrescentou a coluna `canal`. Por padrão, o append exige que o lote
tenha exatamente as mesmas colunas da tabela, e por isso recusa o lote novo.
O que falta é permitir que o esquema **evolua** no momento da escrita, em vez de
jogar a coluna nova fora.
