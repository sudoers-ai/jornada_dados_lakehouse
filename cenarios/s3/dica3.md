Trocar a particao obriga a reescrever a tabela do zero (o Delta nao muda a
particao no lugar). Leia os dados, apague a tabela antiga e regrave por uf:

    det = lago.ler("chamados/s3/pedidos")
    lago.apagar_prefixo("chamados/s3/pedidos/")
    lago.escrever("chamados/s3/pedidos", det, mode="overwrite", partition_by=["uf"])
