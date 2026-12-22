# 4️⃣ Esquema que muda

> ⬅️ [3. Bronze e silver](../03_bronze_e_silver/README.md) · [README principal](../../README.md) · Etapa 4 de 10

| | |
|---|---|
| **Notebook** | `notebooks/04_esquema_que_muda.ipynb` |
| **A prova** | `make conferir e=4` |

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Aula 12 - Formatos de Arquivos (Hudi, Delta, Iceberg)](https://www.youtube.com/watch?v=uqm6x2mjJuA)
- [Contrato de Dados  Evite Problemas e Colabore Melhor](https://www.youtube.com/shorts/34VocKcma38) — corte rápido
<!-- videos:fim -->

## 🎯 Por que esta etapa existe

A origem ganhou uma coluna nova: `canal` (web ou app). Numa tabela sem esquema aberto, isso quebraria a carga. No Delta, a **evolução de esquema** deixa a coluna entrar sem recriar a tabela: a carga antiga (sem canal) e a nova (com canal) convivem. As linhas antigas ficam com `canal` nulo, e tudo bem.

## ▶️ Passo a passo

1. Abra **`notebooks/04_esquema_que_muda.ipynb`** no JupyterLab (`make jupyter` mostra o endereço).
2. Rode as células em ordem, lendo o texto de cada seção. O código já vem pronto: a sua parte é entender o que cada passo faz e observar os números.
3. Rode a última célula, a prova.

## ✅ A prova

No notebook, `conferir(4)`. Ou, no terminal, na pasta do repositório:

```bash
make conferir e=4
```

A conferência olha o **estado** do lago e do DW — não o que você digitou. Saiu algum ❌? Cada um diz o que está diferente e como resolver. Corrija no notebook, rode de novo e confira outra vez: o comando pode ser repetido à vontade.

## ✍️ Sua vez

O notebook grava quantas linhas da silver já têm `canal` preenchido. A conferência confere que a coluna entrou sem duplicar pedidos.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=4` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Rodei o notebook inteiro, sem erro
* [ ] `make conferir e=4` terminou com **✅ Etapa 4 concluída**

---

# ➡️ Continue em [trilha/05_gold/README.md](../05_gold/README.md)
