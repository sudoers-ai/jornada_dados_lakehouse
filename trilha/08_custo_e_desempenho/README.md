# 8️⃣ Custo e desempenho

> ⬅️ [7. Voltar no tempo](../07_voltar_no_tempo/README.md) · [README principal](../../README.md) · Etapa 8 de 10

| | |
|---|---|
| **Notebook** | `notebooks/08_custo_e_desempenho.ipynb` |
| **A prova** | `make conferir e=8` |

## 🎯 Por que esta etapa existe

Muitos arquivos pequenos deixam a leitura lenta e cara: o motor abre dezenas de arquivos para ler pouca coisa. Esta etapa mede o problema e resolve com duas alavancas: **particionar** (por UF, para ler só a partição que importa) e **compactar** (juntar os arquivos pequenos em poucos grandes). Menos arquivos, menos bytes lidos.

## ▶️ Passo a passo

1. Abra **`notebooks/08_custo_e_desempenho.ipynb`** no JupyterLab (`make jupyter` mostra o endereço).
2. Rode as células em ordem, lendo o texto de cada seção. As células da aula já vêm prontas.
3. Na célula que começa com `# SUA VEZ`, escreva a sua parte (está descrita abaixo e no próprio notebook). Com ela em branco, a etapa não fecha.
4. Rode as células seguintes e a última, a prova.

## ✅ A prova

No notebook, `conferir(8)`. Ou, no terminal, na pasta do repositório:

```bash
make conferir e=8
```

A conferência olha o **estado** do lago e do DW — não o que você digitou. Saiu algum ❌? Cada um diz o que está diferente e como resolver. Corrija no notebook, rode de novo e confira outra vez: o comando pode ser repetido à vontade.

## ✍️ Sua vez

Escrever a chamada que compacta a tabela `gold/faturamento_part`.

A conferência confere que o número de arquivos caiu e bate com o estado atual da tabela.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se travar» do curso, rode `make conferir e=8` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Escrevi a minha «Sua vez» e rodei o notebook inteiro, sem erro
* [ ] `make conferir e=8` terminou com **✅ Etapa 8 concluída**

---

# ➡️ Continue em [trilha/09_catalogo_e_documentos/README.md](../09_catalogo_e_documentos/README.md)

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Como Spark Processa Dados  Particionamento é Essencial!](https://www.youtube.com/shorts/0MiaV2wY-gg) — corte rápido
<!-- videos:fim -->
