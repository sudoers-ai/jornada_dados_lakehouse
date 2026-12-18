# -*- coding: utf-8 -*-
"""
Prova de que nenhuma etapa passa sem o trabalho feito.

    make testar-sem-solucao   (parte das etapas; os chamados sao testados depois)

Apaga o lago e as respostas (o DW de referencia fica) e confere que cada
etapa REPROVA. Falha se alguma etapa passar so com o ambiente no ar.
Nao imprime numeros, gabarito nem saida de consulta: so o nome do item.
"""
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.banco import F, R, V          # noqa: E402
from liga.conferir import conferiu      # noqa: E402
from liga.etapas import ETAPAS          # noqa: E402
from liga.limpar import limpar          # noqa: E402

OK = "[ok]"
X = "[x]"


def main():
    limpar()
    falhas = []
    for n, nome, _ in ETAPAS:
        if conferiu(n):
            falhas.append(n)
            print("  %s%s etapa %d (%s): passou SEM o trabalho feito%s" % (R, X, n, nome, F))
        else:
            print("  %s%s%s etapa %d (%s) reprova no vazio" % (V, OK, F, n, nome))
    if falhas:
        print("%s%s %d etapa(s) passaram sem solucao: %s%s"
              % (R, X, len(falhas), ", ".join(map(str, falhas)), F))
        return 1
    print("%s%s todas as etapas reprovam sem o trabalho feito.%s" % (V, OK, F))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
