#!/usr/bin/env bash
# Confere Docker, portas e memoria ANTES de subir.
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh 2>/dev/null || { V="\033[92m"; A="\033[93m"; R="\033[91m"; C="\033[90m"; N="\033[1m"; F="\033[0m"; }
[ -f .env ] && set -a && . ./.env && set +a
echo
if docker info >/dev/null 2>&1; then
  echo -e "  ${V}✅${F} Docker respondendo"
else
  echo -e "  ${R}❌${F} Docker nao respondeu. Abra o Docker Desktop (ou inicie o servico) e tente de novo."; exit 1
fi
for p in "${PORTA_MINIO:-9340}" "${PORTA_MINIO_CONSOLE:-9341}" "${PORTA_POSTGRES:-9342}" "${PORTA_JUPYTER:-9343}"; do
  if ss -ltn 2>/dev/null | grep -q ":$p "; then
    echo -e "  ${A}⚠️${F}  a porta $p esta ocupada. Troque no .env (copie de .env.example) ou libere a porta."
  else
    echo -e "  ${V}✅${F} porta $p livre"
  fi
done
livre=$(free -g 2>/dev/null | awk 'NR==2{print $7}')
if [ -n "${livre:-}" ]; then
  if [ "$livre" -ge 3 ]; then
    echo -e "  ${V}✅${F} memoria disponivel: ${livre} GB (o laboratorio cabe em 8 GB)"
  else
    echo -e "  ${A}⚠️${F}  pouca memoria disponivel (${livre} GB). Feche outros programas antes de subir."
  fi
fi
echo
echo -e "  Tudo certo? ${N}make subir${F}"
echo
