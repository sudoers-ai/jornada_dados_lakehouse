#!/usr/bin/env bash
# Para tudo e APAGA o lago (MinIO) e o DW. O seu trabalho em notebooks/ fica.
set -uo pipefail
cd "$(dirname "$0")/.."
V="\033[92m"; A="\033[93m"; R="\033[91m"; N="\033[1m"; F="\033[0m"
if [ "${SIM:-}" != "1" ]; then
  echo -e "  ${A}Isto APAGA o lago e o DW${F} (os seus notebooks continuam na pasta)."
  read -r -p "  Tem certeza? digite SIM: " r
  [ "$r" = "SIM" ] || { echo "  cancelado."; exit 0; }
fi
docker compose down -v
echo -e "  ${V}✅${F} ambiente e dados apagados. Para recomecar: make subir"
