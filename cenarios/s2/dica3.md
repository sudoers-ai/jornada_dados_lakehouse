Troque o append por um merge da gold com `g` como origem:

    import pyarrow as pa
    (lago.dt("chamados/s2/gold")
        .merge(source=pa.Table.from_pandas(g, preserve_index=False),
               predicate="target.dia = source.dia AND target.uf = source.uf",
               source_alias="source", target_alias="target")
        .when_matched_update_all()
        .when_not_matched_insert_all()
        .execute())
