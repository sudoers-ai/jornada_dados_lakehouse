#!/usr/bin/env bash
# Roda a carga dentro do container do jupyter. Idempotente.
set -euo pipefail
cd "$(dirname "$0")/.."
python -m carga.carregar "$@"
