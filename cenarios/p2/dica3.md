Filtre a bronze antes de gravar. Por exemplo:

    validos = {"pago", "cancelado", "devolvido"}
    silver = bronze[(bronze["valor"] > 0) & (bronze["qtd"] > 0) & (bronze["status"].isin(validos))]

Depois grave `silver` normalmente.
