# 2️⃣ A tabela com ACID

> ⬅️ [1. O pântano](../01_o_pantano/README.md) · [README principal](../../README.md) · Etapa 2 de 10

| | |
|---|---|
| **Notebook** | `notebooks/02_a_tabela_com_acid.ipynb` |
| **A prova** | `make conferir e=2` |

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Aula 10 - DeltaLake](https://www.youtube.com/watch?v=BQwbPlHTvFk)
- [Aula 11 - Delta parquet](https://www.youtube.com/watch?v=oZlhQDpP2o0)
<!-- videos:fim -->

## 🎯 Por que esta etapa existe

A mesma carga, agora numa tabela Delta Lake. Cada carga vira uma transação (uma *versão*). O que muda é a garantia ACID: toda leitura enxerga uma versão fechada — nunca a metade de uma escrita. O bronze guarda o dado **como chegou**, inclusive os dias que as duas cargas trouxeram em dobro; limpar isso é a próxima etapa, mas agora sem risco de leitura suja.

## ▶️ Passo a passo

1. Abra **`notebooks/02_a_tabela_com_acid.ipynb`** no JupyterLab (`make jupyter` mostra o endereço).
2. Rode as células em ordem, lendo o texto de cada seção. O código já vem pronto: a sua parte é entender o que cada passo faz e observar os números.
3. Rode a última célula, a prova.

## ✅ A prova

No notebook, `conferir(2)`. Ou, no terminal, na pasta do repositório:

```bash
make conferir e=2
```

A conferência olha o **estado** do lago e do DW — não o que você digitou. Saiu algum ❌? Cada um diz o que está diferente e como resolver. Corrija no notebook, rode de novo e confira outra vez: o comando pode ser repetido à vontade.

## ✍️ Sua vez

O notebook grava a leitura feita durante a 2ª carga. A conferência confirma que ela é uma **versão fechada** (a carga A inteira), e não uma mistura.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=2` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Rodei o notebook inteiro, sem erro
* [ ] `make conferir e=2` terminou com **✅ Etapa 2 concluída**

---

# ➡️ Continue em [trilha/03_bronze_e_silver/README.md](../03_bronze_e_silver/README.md)
