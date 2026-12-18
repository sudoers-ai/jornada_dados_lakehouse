# 📖 Glossário

> ⬅️ [README principal](../README.md)

**Lakehouse** — um data lake (arquivos em object storage) com as garantias de um data
warehouse (transações, esquema, consultas SQL). O melhor dos dois.

**Delta Lake** — um formato de tabela aberto, sobre arquivos Parquet, que adiciona um log de
transações. É ele que dá ACID, versões e evolução de esquema.

**ACID** — a garantia de que uma carga ou é aplicada inteira ou não é aplicada. Uma leitura
nunca pega a metade de uma escrita.

**Camadas (medalhão)** — **bronze** (o dado como chegou), **silver** (limpo e com contrato) e
**gold** (pronto para consumo, o painel).

**Object storage / MinIO** — guarda arquivos (objetos) em *buckets*, como a nuvem (S3). O
MinIO é um S3 que roda na sua máquina.

**Data Warehouse (DW)** — o banco com os números oficiais do negócio. Aqui, o painel da Liga.

**Evolução de esquema** — adicionar/alterar colunas de uma tabela sem recriá-la.

**Time travel** — ler ou restaurar uma versão anterior da tabela.

**MERGE (upsert)** — numa carga, atualizar o que mudou e inserir o que é novo, de uma vez.

**Idempotente** — rodar a mesma carga duas vezes dá o mesmo resultado.

**Compactação (OPTIMIZE)** — juntar muitos arquivos pequenos em poucos grandes, sem mudar os
dados, para ler mais rápido.

**Particionamento** — guardar os dados em pastas por uma coluna (ex.: UF), para ler só a
parte que importa.

**Catálogo** — o inventário das tabelas, com dono, versão e permissão de cada uma.
