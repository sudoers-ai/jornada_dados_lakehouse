# 🔟 O desenho

> ⬅️ [9. Catálogo e documentos para RAG](../09_catalogo_e_documentos/README.md) · [README principal](../../README.md) · Etapa 10 de 10

| | |
|---|---|
| **Notebook** | `notebooks/10_o_desenho.ipynb` |
| **A prova** | `make conferir e=10` |

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Aula 17 -  Data Lake vs  DW vs Lake House](https://www.youtube.com/watch?v=fypYvwFgwNQ)
- [Aula 04 - Data Mesh](https://www.youtube.com/watch?v=NbyxUyfEU-w)
- [Data Mesh não é só uma moda](https://www.youtube.com/shorts/NBCD5AgqPBs) — corte rápido
<!-- videos:fim -->

## 🎯 Por que esta etapa existe

Fechando: o desenho do lakehouse da Liga, com os **trade-offs** de custo e desempenho. A regra desta etapa é que a decisão use as **suas medições** — não um palpite. Você já mediu o ganho da compactação na etapa 8; aqui o desenho tem que ser coerente com esse número.

## ▶️ Passo a passo

1. Abra **`notebooks/10_o_desenho.ipynb`** no JupyterLab (`make jupyter` mostra o endereço).
2. Rode as células em ordem, lendo o texto de cada seção. As células da aula já vêm prontas.
3. Na célula que começa com `# SUA VEZ`, escreva a sua parte (está descrita abaixo e no próprio notebook). Com ela em branco, a etapa não fecha.
4. Rode as células seguintes e a última, a prova.

## ✅ A prova

No notebook, `conferir(10)`. Ou, no terminal, na pasta do repositório:

```bash
make conferir e=10
```

A conferência olha o **estado** do lago e do DW — não o que você digitou. Saiu algum ❌? Cada um diz o que está diferente e como resolver. Corrija no notebook, rode de novo e confira outra vez: o comando pode ser repetido à vontade.

## ✍️ Sua vez

Preencher as três decisões do desenho: `formato`, `particionar_gold_por` e `ganho` (antes dividido por depois, com uma casa decimal).

A conferência confere que o ganho é o **mesmo** que você mediu na etapa 8: a decisão usa os seus números.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se travar» do curso, rode `make conferir e=10` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Escrevi a minha «Sua vez» e rodei o notebook inteiro, sem erro
* [ ] `make conferir e=10` terminou com **✅ Etapa 10 concluída**

---

# 🏁 Trilha completa!

Agora os chamados do dia a dia: [desafios](../../cenarios/README.md) — comece com `make cenario c=j1`.
