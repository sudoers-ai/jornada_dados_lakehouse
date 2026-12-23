# -*- coding: utf-8 -*-
"""
Executa os notebooks da trilha, em ordem, do jeito que o aluno faria.
Ferramenta de quem MANTEM o repositorio:

    make testar-trilha

Antes, apaga o lago e as respostas. Cada notebook, como o aluno o recebe (com a
«Sua vez» em branco), tem de rodar sem erro e a etapa tem de REPROVAR.
Com as solucoes (liga/gabarito.py, que vem de fora, por make testar-com-solucao),
a mesma etapa tem de APROVAR em seguida, as burlas tem de reprovar e uma
tentativa errada nao pode impedir a certa.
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

try:
    from liga.gabarito import aplicar, burlas
except ModuleNotFoundError as e:
    if e.name != "liga.gabarito":
        raise
    aplicar = burlas = None


def rodar(n):
    nb = nbformat.read(os.path.join(RAIZ, notebook(n)), as_version=4)
    ExecutePreprocessor(timeout=1800, kernel_name="python3").preprocess(
        nb, {"metadata": {"path": os.path.join(RAIZ, "notebooks")}})


def main():
    if "--com-solucao" in sys.argv and not aplicar:
        print("%s❌ faltam as soluções: não há liga/gabarito.py%s" % (R, F))
        return 1
    limpar()
    for n, _, _ in ETAPAS:
        inicio = time.time()
        try:
            rodar(n)
        except Exception as e:      # noqa: BLE001
            print("%s❌ %s: %s%s" % (R, notebook(n), str(e)[-1500:], F))
            return 1
        if conferiu(n):
            print("%s❌ a prova da etapa %d passa com a «Sua vez» em branco%s" % (R, n, F))
            return 1
        if aplicar and not aplicar(n, conferir_depois=False):
            return 1
        if aplicar and not conferiu(n):
            print("%s❌ a prova da etapa %d nao fechou com a solucao%s" % (R, n, F))
            conferiu(n, silencioso=False)
            return 1
        if burlas and not burlas(n):
            return 1
        print("%s✅ %s%s %s(%.0fs)%s" % (V, notebook(n), F, C, time.time() - inicio, F), flush=True)
    if not aplicar:
        print("%s✅ todas as etapas reprovam com a «Sua vez» em branco.%s" % (V, F))
        return 0
    print()
    return 0 if conferiu(None, silencioso=False) else 1


if __name__ == "__main__":
    raise SystemExit(main())
