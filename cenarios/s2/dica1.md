Rode o script. Ele chama `carga_noturna()` duas vezes, simulando duas noites.
Com `mode="append"`, a primeira noite junta a janela nova (certo), mas a segunda
junta de novo, e os dias recentes ficam com (dia, uf) em dobro. Faturamento
inflado. O trade-off: refazer tudo e simples mas lento (e aqui ate perde os dias
antigos); o incremental processa so a janela, mas tem que casar com o que ja existe.
