# 🔟 O desenho

> ⬅️ [9. Catálogo e documentos para RAG](../09_catalogo_e_documentos/README.md) · [README principal](../../README.md) · Etapa 10 de 10

| | |
|---|---|
| **Notebook** | `notebooks/10_o_desenho.ipynb` |
| **A prova** | `make conferir e=10` |

## 📺 Antes de começar (opcional)

- [Data Lake vs DW vs Lakehouse](https://www.youtube.com/watch?v=fypYvwFgwNQ&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT)
- [Data Mesh](https://www.youtube.com/watch?v=NbyxUyfEU-w&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT)

## 🎯 Por que esta etapa existe

Fechando: o desenho do lakehouse da Liga, com os **trade-offs** de custo e desempenho. A regra desta etapa é que a decisão use as **suas medições** — não um palpite. Você já mediu o ganho da compactação na etapa 8; aqui o desenho tem que ser coerente com esse número.

## ▶️ Passo a passo

1. Abra **`notebooks/10_o_desenho.ipynb`** no JupyterLab (`make jupyter` mostra o endereço).
2. Rode as células em ordem, lendo o texto de cada seção. O código já vem pronto: a sua parte é entender o que cada passo faz e observar os números.
3. Rode a última célula, a prova.

## ✅ A prova

No notebook, `conferir(10)`. Ou, no terminal, na pasta do repositório:

```bash
make conferir e=10
```

A conferência olha o **estado** do lago e do DW — não o que você digitou. Saiu algum ❌? Cada um diz o que está diferente e como resolver. Corrija no notebook, rode de novo e confira outra vez: o comando pode ser repetido à vontade.

## ✍️ Sua vez

O notebook grava o formato, o particionamento e o ganho de compactação que você mediu. A conferência confere que o ganho é o **mesmo** que você mediu na etapa 8: a decisão usa os seus números.

Travou de vez? `make gabarito e=10` roda o notebook da etapa por você.

## ✅ Antes de seguir

* [ ] Rodei o notebook inteiro, sem erro
* [ ] `make conferir e=10` terminou com **✅ Etapa 10 concluída**

---

# 🏁 Trilha completa!

Agora os chamados do dia a dia: [desafios](../../cenarios/README.md) — comece com `make cenario c=j1`.
