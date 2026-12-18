Use o merge da tabela Delta, com a correcao como origem (o Delta trabalha com
tabelas Arrow):

    import pyarrow as pa
    correcao = lago.ler("chamados/p3/correcao")
    (lago.dt("chamados/p3/pedidos")
        .merge(source=pa.Table.from_pandas(correcao, preserve_index=False),
               predicate="target.id_pedido = source.id_pedido",
               source_alias="source", target_alias="target")
        .when_matched_update_all()
        .when_not_matched_insert_all()
        .execute())
