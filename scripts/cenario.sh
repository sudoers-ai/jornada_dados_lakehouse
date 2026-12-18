#!/usr/bin/env bash
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh
exigir_no_ar || exit 1
no_jupyter python -W ignore::RuntimeWarning -m liga.cenarios "$@"
