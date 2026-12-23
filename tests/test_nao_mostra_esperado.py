# -*- coding: utf-8 -*-
"""
Etapa em que o aluno grava um numero medido: quando ele erra, a conferencia diz
que nao bateu e NAO mostra o numero certo. Roda sem Docker (o lago, o DW e as
respostas sao de mentira, com numeros inventados).

    python3 tests/test_nao_mostra_esperado.py
"""
import datetime
import os
import sys
import types

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

RESPOSTAS = {}
DIAS = [datetime.date(2001, 1, 1) + datetime.timedelta(n) for n in range(60)]


class Coluna(list):
    """O minimo de uma coluna do pandas que as etapas usam."""
    dt = property(lambda s: types.SimpleNamespace(date=Coluna(s)))

    def unique(self):
        return set(self)

    def __le__(self, x):
        return Coluna(v <= x for v in self)

    def __ge__(self, x):
        return Coluna(v >= x for v in self)

    def sum(self):
        return sum(self)

    def notna(self):
        return Coluna(v is not None for v in self)

    def duplicated(self):
        return Coluna([False])

    def any(self):
        return any(self)


class Tabela(dict):
    columns = property(lambda s: list(s))

    def __len__(self):
        return len(next(iter(self.values())))


def modulo(nome, **atributos):
    m = types.ModuleType(nome)
    m.__dict__.update(atributos)
    sys.modules[nome] = m
    return m


# numeros inventados: carga A = 7826 linhas (os 50 primeiros dias); 4321 com canal
FONTE = Tabela(dt_pedido=Coluna(DIAS[0:1] * 7777 + DIAS[1:]))
SILVER = Tabela(canal=Coluna([1] * 4321 + [None] * 679), id_pedido=Coluna(range(5000)))

modulo("pandas")
modulo("liga.lago", fonte=lambda: FONTE, existe=lambda n: True, versao=lambda n: 1,
       ler=lambda n, **k: SILVER, arquivos=lambda n: 6543, historico=lambda n: [],
       listar=lambda p: [],
       schema_colunas=lambda n: ["id_pedido", "dt_pedido", "valor", "uf", "status", "canal"])


class Cursor:
    def execute(self, c):
        pass

    def fetchone(self):
        return (5000,)


modulo("liga.banco", A="", C="", F="", N="", R="", V="", sql=None, executar=None,
       conexao=lambda: types.SimpleNamespace(cursor=Cursor, close=lambda: None))
modulo("liga.resposta", responder=None, minha_resposta=lambda e, c: RESPOSTAS.get((e, c)))
modulo("liga.progresso", progresso=None)

import importlib  # noqa: E402

conferir = importlib.import_module("liga.conferir")


def relatorio(etapa, respostas):
    RESPOSTAS.clear()
    RESPOSTAS.update(respostas)
    rel = conferir.Rel()
    conferir._CHECKS[etapa](rel)
    return "\n".join(rel.linhas)


def formas(n):
    return (str(n), conferir._fmt(n))


CASOS = [
    # (etapa, respostas erradas, o que o aluno digitou, o numero certo)
    (2, {(2, "leitura_delta"): 11}, "11", 7826),
    (3, {(3, "duplicadas_removidas"): 12}, "12", conferir._raw_esperado() - 5000),
    (4, {(4, "linhas_com_canal"): 13}, "13", 4321),
    (8, {(8, "arquivos_antes"): 9000, (8, "arquivos_depois"): 14}, "14", 6543),
    (10, {(10, "formato"): "x", (10, "particionar_gold_por"): "y", (10, "ganho_compactacao"): 15,
          (8, "arquivos_antes"): 8700, (8, "arquivos_depois"): 100}, "15", 87.0),
]


def dica_do_nao_bateu():
    """O «nao bateu» vem com o que conferir, sem o numero certo; canal todo
    vazio e dito antes (e continua reprovando)."""
    falhas = []
    for etapa, chave, certo in ((3, "duplicadas_removidas", conferir._raw_esperado() - 5000),
                                (4, "linhas_com_canal", 4321)):
        linhas = relatorio(etapa, {(etapa, chave): 12}).splitlines()
        i = next(n for n, ln in enumerate(linhas) if "nao bateu" in ln)
        dica = linhas[i + 1] if i + 1 < len(linhas) else ""
        if not dica.startswith("       "):
            falhas.append("etapa %d: o «nao bateu» nao diz o que conferir" % etapa)
        elif any(f in dica for f in formas(certo)):
            falhas.append("etapa %d: a dica mostra o numero certo: %s" % (etapa, dica.strip()))
    antes = SILVER["canal"]
    SILVER["canal"] = Coluna([None] * len(antes))
    try:
        texto = relatorio(4, {(4, "linhas_com_canal"): 13})
    finally:
        SILVER["canal"] = antes
    if "❌ nenhuma linha da silver tem canal" not in texto or "nao bateu" in texto:
        falhas.append("etapa 4 com o canal todo vazio: a mensagem nao diz que esta vazio:\n%s" % texto)
    return falhas


def recusas():
    """Texto onde se espera numero diz que falta um numero (sem a conferencia
    quebrar), e o desenho da etapa 10 nao aceita qualquer palavra."""
    falhas = []
    for etapa, chave in ((2, "leitura_delta"), (3, "duplicadas_removidas"),
                         (4, "linhas_com_canal"), (8, "arquivos_antes")):
        outras = {(8, "arquivos_depois"): 14} if etapa == 8 else {}
        try:
            texto = relatorio(etapa, {**outras, (etapa, chave): "muitas"})
        except Exception as e:      # noqa: BLE001
            texto = "quebrou: %r" % e
        if "falta um número em %s" % chave not in texto:
            falhas.append("etapa %d com texto em %s: nao diz que falta um numero:\n%s" % (etapa, chave, texto))
    medidas = {(8, "arquivos_antes"): 8700, (8, "arquivos_depois"): 100}
    for formato, coluna, recusa in (("parquet", "uf", "o formato 'parquet'"),
                                    ("delta", "dia", "particionada por 'dia'")):
        texto = relatorio(10, {**medidas, (10, "formato"): formato,
                               (10, "particionar_gold_por"): coluna, (10, "ganho_compactacao"): 87.0})
        if not any("❌" in ln and recusa in ln for ln in texto.splitlines()):
            falhas.append("etapa 10 aceitou formato=%s particao=%s:\n%s" % (formato, coluna, texto))
    return falhas


def main():
    falhas = dica_do_nao_bateu() + recusas()
    for etapa, respostas, digitado, certo in CASOS:
        texto = relatorio(etapa, respostas)
        ruim = [ln for ln in texto.splitlines() if "❌" in ln and "(%s)" % digitado in ln
                or "❌" in ln and " %s " % digitado in ln]
        if not ruim:
            falhas.append("etapa %d: a resposta errada (%s) nao foi recusada:\n%s" % (etapa, digitado, texto))
        elif any(f in ln for ln in ruim for f in formas(certo)):
            falhas.append("etapa %d: a mensagem mostra o numero certo:\n%s" % (etapa, ruim[0]))
    for f in falhas:
        print("❌ " + f)
    if not falhas:
        print("✅ a resposta errada nao revela o numero certo (%d casos) e diz o que conferir" % len(CASOS))
    return 1 if falhas else 0


if __name__ == "__main__":
    raise SystemExit(main())
