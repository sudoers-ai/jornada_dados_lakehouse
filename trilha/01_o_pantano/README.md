# 1️⃣ O pântano

> ⬅️ [README principal](../../README.md) · Etapa 1 de 10

| | |
|---|---|
| **Notebook** | `notebooks/01_o_pantano.ipynb` |
| **A prova** | `make conferir e=1` |

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Jornada Engenheiro de Dados 05 - A importância da ACID](https://www.youtube.com/watch?v=3GlHqI0LP9w)
- [Aula 09 -  Simulando Delta](https://www.youtube.com/watch?v=ErSE1YH3oOk)
<!-- videos:fim -->

## 🎯 Por que esta etapa existe

O data lake da Liga virou um pântano: duas cargas rodaram ao mesmo tempo gravando arquivos Parquet soltos na mesma pasta, e o relatório leu metade de cada uma. Esta etapa reproduz a falha. Arquivos soltos não têm transação: uma leitura no meio de uma escrita pega um estado parcial, e ninguém percebe. É o problema que o resto da trilha cura.

## ▶️ Passo a passo

1. Abra **`notebooks/01_o_pantano.ipynb`** no JupyterLab (`make jupyter` mostra o endereço).
2. Rode as células em ordem, lendo o texto de cada seção. As células da aula já vêm prontas.
3. Na célula que começa com `# SUA VEZ`, escreva a sua parte (está descrita abaixo e no próprio notebook). Com ela em branco, a etapa não fecha.
4. Rode as células seguintes e a última, a prova.

## ✅ A prova

No notebook, `conferir(1)`. Ou, no terminal, na pasta do repositório:

```bash
make conferir e=1
```

A conferência olha o **estado** do lago e do DW — não o que você digitou. Saiu algum ❌? Cada um diz o que está diferente e como resolver. Corrija no notebook, rode de novo e confira outra vez: o comando pode ser repetido à vontade.

## ✍️ Sua vez

Preencher `leitura_suja`: quantos pedidos o relatório lê na pasta `pantano/pedidos/` enquanto a carga B ainda não terminou. É um número inteiro, contado pelo seu código.

A conferência confirma que esse número **não bate** com a verdade do DW: é a prova de que o pântano não isola nada.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se travar» do curso, rode `make conferir e=1` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Escrevi a minha «Sua vez» e rodei o notebook inteiro, sem erro
* [ ] `make conferir e=1` terminou com **✅ Etapa 1 concluída**

---

# ➡️ Continue em [trilha/02_a_tabela_com_acid/README.md](../02_a_tabela_com_acid/README.md)
