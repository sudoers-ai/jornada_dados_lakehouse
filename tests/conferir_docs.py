# -*- coding: utf-8 -*-
"""
Confere se a documentacao e os notebooks estao coerentes. Roda sem Docker:

    make testar-docs    (ou: python3 tests/conferir_docs.py)

O que e conferido:
  1. todo link relativo citado nos .md e nos notebooks existe;
  2. todo `make <alvo>` citado existe no Makefile;
  3. todo `e=<etapa>` citado e uma etapa da trilha (1 a 10);
  4. cada roteiro de etapa (trilha/NN/README.md) tem a prova (make conferir e=N)
     e uma secao "Sua vez";
  5. cada notebook da trilha tem uma secao "Sua vez" e chama conferir(N);
  6. os notebooks estao SEM saida (o aluno os recebe limpos);
  7. a celula «# SUA VEZ (etapa N)» de cada notebook vem em branco.
"""
import ast
import json
import os
import re
import sys
from urllib.parse import unquote

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V, R, F = "\033[92m", "\033[91m", "\033[0m"
erros = []
IGNORAR = {".git", "saida", "node_modules", ".ipynb_checkpoints", "chamados", "__pycache__"}
N_ETAPAS = 10


def ler(caminho):
    with open(os.path.join(RAIZ, caminho), encoding="utf-8") as fh:
        return fh.read()


def arquivos(ext):
    for raiz, pastas, nomes in os.walk(RAIZ):
        pastas[:] = [p for p in pastas if p not in IGNORAR]
        for n in nomes:
            if n.endswith(ext):
                yield os.path.relpath(os.path.join(raiz, n), RAIZ)


def textos():
    for md in arquivos(".md"):
        yield md, ler(md)
    for nb in arquivos(".ipynb"):
        cel = json.loads(ler(nb))["cells"]
        yield nb, "\n".join("".join(c["source"]) for c in cel if c["cell_type"] == "markdown")


# 1. links -----------------------------------------------------------------
n_links = 0
for arq, texto in textos():
    sem_codigo = re.sub(r"```.*?```", "", texto, flags=re.S)
    for alvo in re.findall(r"\]\(([^)\s]+)", sem_codigo):
        if re.match(r"(https?|mailto):", alvo) or alvo.startswith("#"):
            continue
        caminho = unquote(alvo.split("#")[0])
        destino = os.path.normpath(os.path.join(RAIZ, os.path.dirname(arq), caminho))
        n_links += 1
        if not os.path.exists(destino):
            erros.append("%s: link quebrado -> %s" % (arq, alvo))

# 2 e 3. comandos make e etapas -------------------------------------------
# le o Makefile do curso e tambem os alvos vindos de liga.mk (include)
_mk = ler("Makefile")
if os.path.exists(os.path.join(RAIZ, "liga.mk")):
    _mk += "\n" + ler("liga.mk")
alvos_make = set(re.findall(r"^([a-zA-Z0-9_-]+):", _mk, re.M))
n_make = 0
for arq, texto in textos():
    for alvo, resto in re.findall(r"\bmake ([a-z][a-z0-9_-]*)([^\n`|]*)", texto):
        if alvo in ("command", "git"):
            continue
        n_make += 1
        if alvo not in alvos_make:
            erros.append("%s: `make %s` nao existe no Makefile" % (arq, alvo))
        for e in re.findall(r"\be=(\w+)", resto):
            if e != "N" and not (e.isdigit() and 1 <= int(e) <= N_ETAPAS):
                erros.append("%s: `make %s e=%s`: a trilha vai de 1 a %d" % (arq, alvo, e, N_ETAPAS))

# 4. cada roteiro de etapa tem prova e "Sua vez" --------------------------
n_rot = 0
for n in range(1, N_ETAPAS + 1):
    achados = [p for p in os.listdir(os.path.join(RAIZ, "trilha")) if re.match(r"%02d_" % n, p)]
    if not achados:
        erros.append("falta o roteiro da etapa %d em trilha/" % n)
        continue
    txt = ler(os.path.join("trilha", achados[0], "README.md"))
    n_rot += 1
    if ("conferir e=%d" % n) not in txt:
        erros.append("trilha/%s/README.md: nao cita make conferir e=%d" % (achados[0], n))
    if "Sua vez" not in txt:
        erros.append("trilha/%s/README.md: nao tem a secao 'Sua vez'" % achados[0])

# 5. cada notebook tem "Sua vez" e conferir(N) ----------------------------
for n in range(1, N_ETAPAS + 1):
    nbs = [p for p in os.listdir(os.path.join(RAIZ, "notebooks")) if re.match(r"%02d_" % n, p)]
    if not nbs:
        erros.append("falta o notebook da etapa %d" % n)
        continue
    cel = json.loads(ler(os.path.join("notebooks", nbs[0])))["cells"]
    md = "\n".join("".join(c["source"]) for c in cel if c["cell_type"] == "markdown")
    code = "\n".join("".join(c["source"]) for c in cel if c["cell_type"] == "code")
    if "Sua vez" not in md:
        erros.append("notebooks/%s: nao tem a secao 'Sua vez'" % nbs[0])
    if ("conferir(%d)" % n) not in code:
        erros.append("notebooks/%s: nao chama conferir(%d)" % (nbs[0], n))

# 5b. a «Sua vez» vem em branco: a celula marcada so atribui None ou {} ---
for n in range(1, N_ETAPAS + 1):
    for nb in [p for p in os.listdir(os.path.join(RAIZ, "notebooks")) if re.match(r"%02d_" % n, p)]:
        marcadas = ["".join(c["source"]) for c in json.loads(ler(os.path.join("notebooks", nb)))["cells"]
                    if c["cell_type"] == "code" and "".join(c["source"]).startswith("# SUA VEZ (etapa %d)" % n)]
        if len(marcadas) != 1:
            erros.append("notebooks/%s: precisa de uma celula «# SUA VEZ (etapa %d)»" % (nb, n))
            continue
        for no in ast.parse(marcadas[0]).body:
            vazio = isinstance(no, ast.Assign) and (
                (isinstance(no.value, ast.Constant) and no.value.value is None)
                or (isinstance(no.value, ast.Dict) and not no.value.keys))
            if not vazio:
                erros.append("notebooks/%s: a «Sua vez» veio preenchida" % nb)
                break

# 6. notebooks sem saida ---------------------------------------------------
for nb in sorted(arquivos(".ipynb")):
    if not nb.startswith("notebooks" + os.sep):
        continue
    rodadas = [c for c in json.loads(ler(nb))["cells"]
               if c["cell_type"] == "code" and (c.get("execution_count") or c.get("outputs"))]
    if rodadas:
        erros.append("%s: tem %d celula(s) com saida. O aluno recebe os notebooks limpos: "
                     "git checkout %s (ou make notebooks)" % (nb, len(rodadas), nb))

# o gabarito da trilha fica so no repositorio privado de provas -----------
for _raiz, _pastas, _nomes in os.walk(RAIZ):
    _pastas[:] = [p for p in _pastas
                  if p not in {".git", "__pycache__", "saida", "chamados", "node_modules", ".ipynb_checkpoints"}]
    for _n in _nomes:
        _rel = os.path.relpath(os.path.join(_raiz, _n), RAIZ)
        if any(p.startswith("gabarito") for p in _rel.split(os.sep)):
            erros.append("%s: o gabarito fica so no repositorio privado de provas" % _rel)
        elif _n == "Makefile" or _n.endswith((".py", ".sh", ".md", ".txt", ".ipynb", ".yml", ".mk")):
            with open(os.path.join(_raiz, _n), encoding="utf-8", errors="replace") as _fh:
                if re.search(r"make +gabarit[o]", _fh.read()):
                    erros.append("%s: ainda oferece o atalho de gabarito" % _rel)
with open(os.path.join(RAIZ, "Makefile"), encoding="utf-8") as _fh:
    if re.search(r"^gabarit[o][\w-]*:", _fh.read(), re.M):
        erros.append("Makefile: o alvo de gabarito voltou ao curso")

# quem travou e mandado a uma secao de ajuda que existe ---------------------
_titulos, _citados = set(), []
for _raiz, _pastas, _nomes in os.walk(RAIZ):
    _pastas[:] = [p for p in _pastas if p not in {".git", "__pycache__", "saida", "node_modules", ".ipynb_checkpoints"}]
    for _n in _nomes:
        if not _n.endswith((".md", ".py", ".sh")) or _n == "conferir_docs.py":
            continue
        with open(os.path.join(_raiz, _n), encoding="utf-8", errors="replace") as _fh:
            _txt = _fh.read()
        if _n.endswith(".md"):
            _titulos.update(re.sub(r"^\W+", "", t).strip() for t in re.findall(r"^#+[ \t]+(.+)$", _txt, re.M))
        for _s in re.findall(r"Leia\s+o\s+«([^»]+)»\s+d[ao]\s+(?:etapa|curso),", _txt):
            _citados.append((os.path.relpath(os.path.join(_raiz, _n), RAIZ), _s))
for _arq, _s in _citados:
    if _s not in _titulos:
        erros.append("%s: manda ler o «%s», e nenhuma secao tem esse titulo" % (_arq, _s))

print("links: %d   comandos make: %d   roteiros: %d" % (n_links, n_make, n_rot))
if erros:
    for e in erros:
        print("%s❌%s %s" % (R, F, e))
    print("%s%d problema(s).%s" % (R, len(erros), F))
    sys.exit(1)
print("%s✅ Documentacao e notebooks consistentes.%s" % (V, F))
