# 5️⃣ Gold

> ⬅️ [4. Esquema que muda](../04_esquema_que_muda/README.md) · [README principal](../../README.md) · Etapa 5 de 10

| | |
|---|---|
| **Notebook** | `notebooks/05_gold.ipynb` |
| **A prova** | `make conferir e=5` |

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Aula 08 -  Zonas  e Camada Medalhão](https://www.youtube.com/watch?v=U2IR65IFoRo)
- [Aula 14 - DBT](https://www.youtube.com/watch?v=EOar4HHU7wM)
- [Modelagem Dimensional  Contexto e Evolução dos Dados](https://www.youtube.com/shorts/Pa35qsl8qfw) — corte rápido
<!-- videos:fim -->

## 🎯 Por que esta etapa existe

A camada **gold** é a de consumo: o painel da Liga. Faturamento por dia e UF, só dos pedidos pagos. O teste é duro e é o ponto da etapa: os números têm que **bater com o Data Warehouse**, célula a célula. A gold é onde o lakehouse encontra o BI.

## ▶️ Passo a passo

1. Abra **`notebooks/05_gold.ipynb`** no JupyterLab (`make jupyter` mostra o endereço).
2. Rode as células em ordem, lendo o texto de cada seção. As células da aula já vêm prontas.
3. Na célula que começa com `# SUA VEZ`, escreva a sua parte (está descrita abaixo e no próprio notebook). Com ela em branco, a etapa não fecha.
4. Rode as células seguintes e a última, a prova.

## ✅ A prova

No notebook, `conferir(5)`. Ou, no terminal, na pasta do repositório:

```bash
make conferir e=5
```

A conferência olha o **estado** do lago e do DW — não o que você digitou. Saiu algum ❌? Cada um diz o que está diferente e como resolver. Corrija no notebook, rode de novo e confira outra vez: o comando pode ser repetido à vontade.

## ✍️ Sua vez

Montar a `gold`: faturamento por dia e UF, só dos pedidos pagos, com as colunas `dia`, `uf`, `qtd_pedidos` e `faturamento`.

A conferência compara a sua gold com `dw.faturamento_dia`, linha a linha.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se travar» do curso, rode `make conferir e=5` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Escrevi a minha «Sua vez» e rodei o notebook inteiro, sem erro
* [ ] `make conferir e=5` terminou com **✅ Etapa 5 concluída**

---

# ➡️ Continue em [trilha/06_carga_incremental/README.md](../06_carga_incremental/README.md)
