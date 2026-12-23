# -*- coding: utf-8 -*-
"""A sua vez: o que VOCE mediu e decidiu em cada etapa.

Algumas etapas pedem um numero que so aparece quando voce roda o passo a passo
(quantas linhas a leitura suja devolveu, quantos arquivos sobraram depois da
compactacao...). Voce grava a sua resposta com:

    responder(1, "leitura_suja", 8123)

A conferencia le essa resposta de volta. E por isso que nenhuma etapa passa so
por subir o ambiente: sem a sua medicao, a prova nao fecha.
"""
from liga.banco import conexao


def responder(etapa, chave, valor):
    """Grava (ou atualiza) uma resposta sua. Vazio (None) nao grava nada."""
    if valor is None or (isinstance(valor, str) and not valor.strip()):
        print("  nada gravado: %s (etapa %s) ainda está vazio. Preencha a célula «Sua vez» e rode de novo."
              % (chave, etapa))
        return
    num = txt = None
    try:
        num = float(valor)
    except (TypeError, ValueError):
        txt = str(valor)
    con = conexao()
    try:
        con.cursor().execute(
            "INSERT INTO lab.resposta (etapa, chave, valor_num, valor_txt) VALUES (%s, %s, %s, %s) "
            "ON CONFLICT (etapa, chave) DO UPDATE SET valor_num = EXCLUDED.valor_num, "
            "valor_txt = EXCLUDED.valor_txt, gravado_em = now()",
            (int(etapa), str(chave), num, txt))
    finally:
        con.close()
    print("  gravado: etapa %s, %s = %s" % (etapa, chave, valor))


def minha_resposta(etapa, chave):
    """Devolve a resposta gravada (numero ou texto), ou None."""
    con = conexao()
    try:
        cur = con.cursor()
        cur.execute("SELECT valor_num, valor_txt FROM lab.resposta WHERE etapa = %s AND chave = %s",
                    (int(etapa), str(chave)))
        linha = cur.fetchone()
    finally:
        con.close()
    if not linha:
        return None
    return linha[1] if linha[0] is None else linha[0]
