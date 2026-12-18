#!/usr/bin/env bash
# Espera os containers ficarem saudaveis.
set -uo pipefail
V="\033[92m"; A="\033[93m"; R="\033[91m"; C="\033[90m"; F="\033[0m"
ALVOS=(jornada_dados_lakehouse_minio jornada_dados_lakehouse_postgres jornada_dados_lakehouse_jupyter)
LIMITE=300
estado() {
  local e
  e=$(docker inspect -f '{{if .State.Health}}{{.State.Health.Status}}{{else}}{{.State.Status}}{{end}}' "$1" 2>/dev/null) || e=""
  echo "${e:-ausente}"
}
for c in "${ALVOS[@]}"; do
  inicio=$(date +%s)
  while true; do
    e=$(estado "$c")
    [ "$e" = "healthy" ] && break
    if [ "$e" = "ausente" ]; then
      echo -e "  ${R}❌${F} o container $c nao existe. Rode: make subir"; exit 1
    fi
    agora=$(date +%s)
    if [ $((agora - inicio)) -ge "$LIMITE" ]; then
      echo -e "\n  ${R}❌${F} $c nao ficou pronto em ${LIMITE}s (estado: $e)."
      echo "     Veja o motivo com: docker logs $c | tail -30"; exit 1
    fi
    echo -ne "\r  ${A}⏳${F} esperando $c ... ${C}$((agora - inicio))s${F}   "
    sleep 2
  done
done
