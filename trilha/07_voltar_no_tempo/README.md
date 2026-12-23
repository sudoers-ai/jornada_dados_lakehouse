# 7️⃣ Voltar no tempo

> ⬅️ [6. Carga incremental](../06_carga_incremental/README.md) · [README principal](../../README.md) · Etapa 7 de 10

| | |
|---|---|
| **Notebook** | `notebooks/07_voltar_no_tempo.ipynb` |
| **A prova** | `make conferir e=7` |

## 🎯 Por que esta etapa existe

Alguém rodou um `DELETE` errado na gold e apagou um estado inteiro. Num arquivo comum, seria recuperar do backup. No Delta, cada versão fica guardada: dá para **voltar no tempo** (*time travel*) e restaurar a versão certa — sem perder o histórico, porque o próprio restore vira uma nova versão.

## ▶️ Passo a passo

1. Abra **`notebooks/07_voltar_no_tempo.ipynb`** no JupyterLab (`make jupyter` mostra o endereço).
2. Rode as células em ordem, lendo o texto de cada seção. As células da aula já vêm prontas.
3. Na célula que começa com `# SUA VEZ`, escreva a sua parte (está descrita abaixo e no próprio notebook). Com ela em branco, a etapa não fecha.
4. Rode as células seguintes e a última, a prova.

## ✅ A prova

No notebook, `conferir(7)`. Ou, no terminal, na pasta do repositório:

```bash
make conferir e=7
```

A conferência olha o **estado** do lago e do DW — não o que você digitou. Saiu algum ❌? Cada um diz o que está diferente e como resolver. Corrija no notebook, rode de novo e confira outra vez: o comando pode ser repetido à vontade.

## ✍️ Sua vez

Ler o histórico da gold e preencher `versao_certa`: o número da versão para onde a tabela deve voltar.

A conferência confere que a gold voltou ao estado certo, batendo com o DW.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se travar» do curso, rode `make conferir e=7` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Escrevi a minha «Sua vez» e rodei o notebook inteiro, sem erro
* [ ] `make conferir e=7` terminou com **✅ Etapa 7 concluída**

---

# ➡️ Continue em [trilha/08_custo_e_desempenho/README.md](../08_custo_e_desempenho/README.md)

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [A importância do versionamento de dados](https://www.youtube.com/shorts/kWVAAT_fgEs) — corte rápido
<!-- videos:fim -->
