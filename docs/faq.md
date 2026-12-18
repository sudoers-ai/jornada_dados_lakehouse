# ❓ Tropeços comuns

> ⬅️ [README principal](../README.md)

**`make subir` demora muito na primeira vez.** É o build da imagem (baixa o delta-rs, o
DuckDB e o JupyterLab). Só acontece uma vez.

**Uma porta está ocupada.** As portas vão de 9340 a 9343. Copie `.env.example` para `.env` e
troque a porta que conflita. `make verificar` aponta qual está ocupada.

**`make conferir` diz que o lago ou o DW não respondeu.** Os 3 serviços estão no ar?
`make status`. Se um caiu, `make consertar`.

**A conferência da etapa 5 (gold) não bate.** A gold é só dos pedidos **pagos**, por dia e
UF. Confira se você não contou cancelados/devolvidos e se não ficaram pedidos repetidos
(a dedup da etapa 3).

**Apaguei sem querer / quero refazer.** `make limpar` zera o lago e o DW; `make subir`
recomeça. Os seus notebooks ficam na pasta.

**O MinIO no navegador.** `make minio` mostra o endereço do console (usuário `lakehouse`,
senha `lakehouse-senha`). Dá para ver os arquivos de cada camada do lago.

**Windows.** Trabalhe dentro do WSL2, nunca em `/mnt/c`. Veja [docs/windows.md](windows.md).
