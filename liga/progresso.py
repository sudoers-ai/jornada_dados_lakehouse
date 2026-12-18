# -*- coding: utf-8 -*-
"""O seu placar na trilha:  make progresso  ou  progresso()"""
from liga.banco import C, F, N, V, A
from liga.conferir import conferiu
from liga.etapas import ETAPAS


def progresso():
    feitas = 0
    print()
    print("%sO seu placar%s" % (N, F))
    print()
    for n, nome, _ in ETAPAS:
        ok = conferiu(n)
        if ok:
            feitas += 1
            estado = "%s✅ concluida%s" % (V, F)
        else:
            estado = "%s⏳ a fazer (make conferir e=%d)%s" % (C, n, F)
        print("  Etapa %2d  %-26s %s" % (n, nome, estado))
    total = len(ETAPAS)
    barra = "█" * feitas + "░" * (total - feitas)
    print()
    print("  %s  %d de %d etapas concluidas" % (barra, feitas, total))
    if feitas == total:
        print("  %s🏁 Trilha completa! Agora os chamados do dia a dia: make cenarios%s" % (V, F))
    print()


if __name__ == "__main__":
    progresso()
