# 3️⃣ Bronze e silver

> ⬅️ [2. A tabela com ACID](../02_a_tabela_com_acid/README.md) · [README principal](../../README.md) · Etapa 3 de 10

| | |
|---|---|
| **Notebook** | `notebooks/03_bronze_e_silver.ipynb` |
| **A prova** | `make conferir e=3` |

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Aula 06 -  Zona Raw](https://www.youtube.com/watch?v=vztJ0ni4oY8)
- [Aula 07 -  Zonas](https://www.youtube.com/watch?v=MPjxIrXJB6E)
- [Aula 08 -  Zonas  e Camada Medalhão](https://www.youtube.com/watch?v=U2IR65IFoRo)
- [ETL ou ELT? A escolha certa faz diferença!](https://www.youtube.com/shorts/mx1U1QcI9pk) — corte rápido
<!-- videos:fim -->

## 🎯 Por que esta etapa existe

O **bronze** é o dado como chegou. O **silver** é o dado limpo, com um **contrato** na promoção: um pedido por `id_pedido`, tipos certos, sem os repetidos das duas cargas. É a arquitetura em camadas (medalhão): cada camada tem uma responsabilidade, e o que sai de uma para a outra é contado.

## ▶️ Passo a passo

1. Abra **`notebooks/03_bronze_e_silver.ipynb`** no JupyterLab (`make jupyter` mostra o endereço).
2. Rode as células em ordem, lendo o texto de cada seção. As células da aula já vêm prontas.
3. Na célula que começa com `# SUA VEZ`, escreva a sua parte (está descrita abaixo e no próprio notebook). Com ela em branco, a etapa não fecha.
4. Rode as células seguintes e a última, a prova.

## ✅ A prova

No notebook, `conferir(3)`. Ou, no terminal, na pasta do repositório:

```bash
make conferir e=3
```

A conferência olha o **estado** do lago e do DW — não o que você digitou. Saiu algum ❌? Cada um diz o que está diferente e como resolver. Corrija no notebook, rode de novo e confira outra vez: o comando pode ser repetido à vontade.

## ✍️ Sua vez

Montar a `silver`: um DataFrame com o bronze deduplicado, uma linha por `id_pedido`. O notebook confere o contrato, grava a tabela e conta o que saiu.

A conferência confere que a silver tem um pedido por `id_pedido` e bate com a verdade do DW.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se travar» do curso, rode `make conferir e=3` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Escrevi a minha «Sua vez» e rodei o notebook inteiro, sem erro
* [ ] `make conferir e=3` terminou com **✅ Etapa 3 concluída**

---

# ➡️ Continue em [trilha/04_esquema_que_muda/README.md](../04_esquema_que_muda/README.md)
