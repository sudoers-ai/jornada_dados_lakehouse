# 6️⃣ Carga incremental

> ⬅️ [5. Gold](../05_gold/README.md) · [README principal](../../README.md) · Etapa 6 de 10

| | |
|---|---|
| **Notebook** | `notebooks/06_carga_incremental.ipynb` |
| **A prova** | `make conferir e=6` |

## 🎯 Por que esta etapa existe

Recarregar os 90 dias todo dia é desperdício. A carga incremental processa **só o que mudou** — o último dia — com um **MERGE** (upsert) e o tratamento de exclusões. E precisa ser **idempotente**: rodar duas vezes dá o mesmo resultado. É o que separa um pipeline que escala de um que refaz tudo toda noite.

## ▶️ Passo a passo

1. Abra **`notebooks/06_carga_incremental.ipynb`** no JupyterLab (`make jupyter` mostra o endereço).
2. Rode as células em ordem, lendo o texto de cada seção. As células da aula já vêm prontas.
3. Na célula que começa com `# SUA VEZ`, escreva a sua parte (está descrita abaixo e no próprio notebook). Com ela em branco, a etapa não fecha.
4. Rode as células seguintes e a última, a prova.

## ✅ A prova

No notebook, `conferir(6)`. Ou, no terminal, na pasta do repositório:

```bash
make conferir e=6
```

A conferência olha o **estado** do lago e do DW — não o que você digitou. Saiu algum ❌? Cada um diz o que está diferente e como resolver. Corrija no notebook, rode de novo e confira outra vez: o comando pode ser repetido à vontade.

## ✍️ Sua vez

Preencher `fatia` (a gold só do último dia) e `chave` (a condição do MERGE, um texto com as colunas que identificam uma linha da gold).

A conferência confere que a carga processou só um dia e que a gold segue certa.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se travar» do curso, rode `make conferir e=6` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] Escrevi a minha «Sua vez» e rodei o notebook inteiro, sem erro
* [ ] `make conferir e=6` terminou com **✅ Etapa 6 concluída**

---

# ➡️ Continue em [trilha/07_voltar_no_tempo/README.md](../07_voltar_no_tempo/README.md)
