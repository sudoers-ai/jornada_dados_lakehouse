#!/usr/bin/env bash
# make status - "onde eu parei?": os servicos (etapa 0, ambiente) e o placar da trilha.
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh

if ! docker info >/dev/null 2>&1; then
  echo; echo -e "  ${R}❌${F} O Docker nao esta respondendo. Ele esta aberto? (make verificar)"; echo; exit 1
fi
echo
prontos=0; linha=""
for s in $SERVICOS; do
  case "$(saude "$s")" in
    healthy)  prontos=$((prontos + 1)); bola="${V}●${F}" ;;
    starting) bola="${A}●${F}" ;;
    ausente)  bola="${C}○${F}" ;;
    *)        bola="${R}●${F}" ;;
  esac
  linha="$linha${linha:+   }$bola $s"
done
echo -e "  ${N}0 ambiente${F}   $prontos de 3 servicos prontos"
echo -e "   $linha"
echo
if [ "$prontos" -lt 3 ]; then
  echo -e "  ${A}Os 3 servicos precisam estar prontos para mostrar as etapas da trilha.${F}"
  echo -e "  ${C}Parado ou nao criado? Rode make subir. O motivo: make logs s=NOME${F}"
  echo; exit 0
fi
bash scripts/esperar.sh >/dev/null 2>&1
no_jupyter python -W ignore::RuntimeWarning -m liga.progresso
echo -e "  ${C}As 10 etapas da trilha contam. A etapa 0 (ambiente, acima) e so o laboratorio no ar.${F}"
echo -e "  ${C}O detalhe de uma etapa, item por item: make conferir e=N   (de 1 a 10)${F}"
echo
