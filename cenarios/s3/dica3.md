Trocar a partição obriga a reescrever a tabela do zero (o Delta não muda a
partição no lugar). Leia os dados, apague a tabela antiga e regrave por uf:

    det = lago.ler("chamados/s3/pedidos")
    lago.apagar_prefixo("chamados/s3/pedidos/")
    lago.escrever("chamados/s3/pedidos", det, mode="overwrite", partition_by=["uf"])
