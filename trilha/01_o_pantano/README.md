# 1️⃣ O pântano

> ⬅️ [README principal](../../README.md) · Etapa 1 de 10

| | |
|---|---|
| **Notebook** | `notebooks/01_o_pantano.ipynb` |
| **A prova** | `make conferir e=1` |

## 📺 Antes de começar (opcional)

- [A importância da ACID](https://www.youtube.com/watch?v=3GlHqI0LP9w&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT)
- [Simulando o Delta (o problema das zonas)](https://www.youtube.com/watch?v=ErSE1YH3oOk&list=PLD3-a_5KsN3kBwoeBT78q1ZyARwtwhjwT)

## 🎯 Por que esta etapa existe

O data lake da Liga virou um pântano: duas cargas rodaram ao mesmo tempo gravando arquivos Parquet soltos na mesma pasta, e o relatório leu metade de cada uma. Esta etapa reproduz a falha. Arquivos soltos não têm transação: uma leitura no meio de uma escrita pega um estado parcial, e ninguém percebe. É o problema que o resto da trilha cura.

## ▶️ Passo a passo

1. Abra **`notebooks/01_o_pantano.ipynb`** no JupyterLab (`make jupyter` mostra o endereço).
2. Rode as células em ordem, lendo o texto de cada seção. O código já vem pronto: a sua parte é entender o que cada passo faz e observar os números.
3. Rode a última célula, a prova.

## ✅ A prova

No notebook, `conferir(1)`. Ou, no terminal, na pasta do repositório:

```bash
make conferir e=1
```

A conferência olha o **estado** do lago e do DW — não o que você digitou. Saiu algum ❌? Cada um diz o que está diferente e como resolver. Corrija no notebook, rode de novo e confira outra vez: o comando pode ser repetido à vontade.

## ✍️ Sua vez

O notebook grava a leitura que ela devolveu no meio da escrita. A conferência confirma que esse número **não bate** com a verdade do DW — é a prova de que o pântano não isola nada.

Travou de vez? `make gabarito e=1` roda o notebook da etapa por você.

## ✅ Antes de seguir

* [ ] Rodei o notebook inteiro, sem erro
* [ ] `make conferir e=1` terminou com **✅ Etapa 1 concluída**

---

# ➡️ Continue em [trilha/02_a_tabela_com_acid/README.md](../02_a_tabela_com_acid/README.md)
