# -*- coding: utf-8 -*-
"""
Executa os notebooks da trilha, em ordem, do jeito que o aluno faria.
Ferramenta de quem MANTEM o repositorio:

    make testar-trilha

Antes, apaga o lago e as respostas. Falha se uma celula der erro, se uma
conferencia nao fechar, ou se ela passar ANTES de o notebook da etapa rodar.
"""
import os
import sys
import time

import nbformat
from nbconvert.preprocessors import ExecutePreprocessor

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.banco import C, F, R, V                                # noqa: E402
from liga.conferir import conferiu                               # noqa: E402
from liga.etapas import ETAPAS, notebook                         # noqa: E402
from liga.limpar import limpar                                   # noqa: E402


def main():
    limpar()
    for n, _, _ in ETAPAS:
        if conferiu(n):
            print("%s❌ a prova da etapa %d passa ANTES de o notebook rodar%s" % (R, n, F))
            return 1
        inicio = time.time()
        nb = nbformat.read(os.path.join(RAIZ, notebook(n)), as_version=4)
        try:
            ExecutePreprocessor(timeout=1800, kernel_name="python3").preprocess(
                nb, {"metadata": {"path": os.path.join(RAIZ, "notebooks")}})
        except Exception as e:      # noqa: BLE001
            print("%s❌ %s: %s%s" % (R, notebook(n), str(e)[-1500:], F))
            return 1
        if not conferiu(n):
            print("%s❌ a prova da etapa %d nao fechou depois de rodar o notebook%s" % (R, n, F))
            conferiu(n, silencioso=False)
            return 1
        print("%s✅ %s%s %s(%.0fs)%s" % (V, notebook(n), F, C, time.time() - inicio, F), flush=True)
    print()
    return 0 if conferiu(None, silencioso=False) else 1


if __name__ == "__main__":
    raise SystemExit(main())
