# -*- coding: utf-8 -*-
"""Apaga o lago (as camadas Delta) e as respostas, para refazer a trilha do zero.
O DW (schema dw) e os documentos (lab.documento) ficam: sao a referencia."""
from liga import lago
from liga.banco import conexao


def limpar():
    lago.apagar_tudo()
    lago.criar_bucket()
    con = conexao()
    try:
        con.cursor().execute("TRUNCATE lab.resposta")
    finally:
        con.close()


if __name__ == "__main__":
    limpar()
    print("lago e respostas apagados.")
