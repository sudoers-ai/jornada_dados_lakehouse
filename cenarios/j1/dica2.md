**O que esta errado:** `chamados/j1/pedidos` tem linhas repetidas (o mesmo `id_pedido` aparece duas vezes, porque a carga rodou duas vezes). O `groupby` esta contando as repetidas.
