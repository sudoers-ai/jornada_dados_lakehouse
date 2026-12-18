# 🛠️ O que cada `make` faz em `docker`

> ⬅️ [README principal](../README.md)

Nada aqui é mágica: todo `make` é um atalho para comandos `docker`. A lista completa
está em `make ajuda`.

| `make` | O que roda, por baixo |
|---|---|
| `make instalar` | `docker compose pull` (baixa as imagens da família 2027.1; só na 1ª vez) |
| `make subir` | `docker compose up -d` + espera + carga do DW |
| `make status` | lê o estado dos containers e roda o placar da trilha |
| `make conferir e=N` | `docker compose exec jupyter python -m liga.conferir N` |
| `make gabarito e=N` | executa o notebook da etapa dentro do jupyter |
| `make carregar` | `python -m carga.carregar` dentro do jupyter |
| `make psql` | abre o `psql` no container do PostgreSQL |
| `make minio` | mostra o endereço do console do MinIO |
| `make derruba` | `docker compose down` (mantém os volumes) |
| `make limpar` | `docker compose down -v` (apaga o lago e o DW) |
| `make logs s=NOME` | `docker compose logs -f NOME` |

O lago fica num volume do MinIO; o DW, num volume do PostgreSQL. `make derruba` não apaga
nada; só `make limpar` apaga.
