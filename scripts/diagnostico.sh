#!/usr/bin/env bash
# Junta tudo que o instrutor precisa para te ajudar.
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh 2>/dev/null || true
echo "=== docker compose ps ==="; docker compose ps 2>&1 || true
echo "=== servicos ==="; for s in minio postgres jupyter; do echo "$s: $(saude "$s")"; done
echo "=== memoria ==="; free -g 2>&1 | head -2 || true
echo "=== logs (ultimas linhas) ==="
for s in minio postgres jupyter; do echo "--- $s ---"; docker logs "jornada_dados_lakehouse_$s" 2>&1 | tail -15; done
