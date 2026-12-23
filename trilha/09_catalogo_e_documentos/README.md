# 9️⃣ Catálogo e documentos para RAG

> ⬅️ [8. Custo e desempenho](../08_custo_e_desempenho/README.md) · [README principal](../../README.md) · Etapa 9 de 10

| | |
|---|---|
| **Notebook** | `notebooks/09_catalogo_e_documentos.ipynb` |
| **A prova** | `make conferir e=9` |

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Aula 02 - Governança de Dados](https://www.youtube.com/watch?v=SaSXiymcBUE)
- [Aula 03 - Ferramentas e metodologia para governança](https://www.youtube.com/watch?v=p-1COTAHoS4)
- [Dado não estruturado também tem valor](https://www.youtube.com/shorts/xqwtyWzLCPk) — corte rápido
<!-- videos:fim -->

## 🎯 Por que esta etapa existe

Dado sem **dono**, **versão** e **permissão** é dado que ninguém confia — e que vaza. Esta etapa monta o **catálogo** técnico das tabelas do lago e governa os **documentos** da loja (dono, origem, permissão), deixando-os prontos para a disciplina de RAG. Quem pode ver cada documento é decisão sua, e ela é parte do trabalho.

## ▶️ Passo a passo

1. Abra **`notebooks/09_catalogo_e_documentos.ipynb`** no JupyterLab (`make jupyter` mostra o endereço).
2. Rode as células em ordem, lendo o texto de cada seção. As células da aula já vêm prontas.
3. Na célula que começa com `# SUA VEZ`, escreva a sua parte (está descrita abaixo e no próprio notebook). Com ela em branco, a etapa não fecha.
4. Rode as células seguintes e a última, a prova.

## ✅ A prova

No notebook, `conferir(9)`. Ou, no terminal, na pasta do repositório:

```bash
make conferir e=9
```

A conferência olha o **estado** do lago e do DW — não o que você digitou. Saiu algum ❌? Cada um diz o que está diferente e como resolver. Corrija no notebook, rode de novo e confira outra vez: o comando pode ser repetido à vontade.

## ✍️ Sua vez

Decidir o dono e a permissão de cada tabela e a permissão de cada documento, nos três dicionários da célula «Sua vez».

A conferência confere que o catálogo cobre todas as tabelas, que cada permissão é uma das três e que todo documento tem a sua, sem deixar dado pessoal aberto demais.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se travar» do curso, rode `make conferir e=9` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Escrevi a minha «Sua vez» e rodei o notebook inteiro, sem erro
* [ ] `make conferir e=9` terminou com **✅ Etapa 9 concluída**

---

# ➡️ Continue em [trilha/10_o_desenho/README.md](../10_o_desenho/README.md)
