# 🚨 Os chamados do dia a dia: como são feitos

> ⬅️ [README principal](../README.md)

Para quem mantém o repositório. O aluno usa só os comandos do README
(`make cenario`, `make dica`, `make conferir c=`).

## Um chamado é uma pasta

| Arquivo | O que é |
|---|---|
| `chamado.md` | o pedido: `# Título`, `**De:** quem pediu`, o que é "resolvido" e o passo a passo |
| `dica1.md` a `dica3.md` | onde olhar, o que está errado, como resolver |
| `modelo.py` | o arquivo do aluno: vira `chamados/<c>.py` ao abrir |
| `cenario.py` | `abrir()`, `desfazer()` e `conferir(aberto_em)` — este devolve `[(ok, texto)]` |

O estado do aluno fica em `.cenarios.json` e na pasta `chamados/`, os dois fora do git.

## As regras

* **Nenhum atalho resolve.** O defeito fica numa peça nova (o prefixo `chamados/` no lago), que nem o `make gabarito` nem o `make carregar` consertam.
* **Só vale com o chamado aberto:** sem o `make cenario`, o `make conferir c=` reprova.
* **A última linha diz o que falta**, em português: é ela que a Jornada mostra.
* **O repositório não sabe de moedas.** O relógio e as moedas são da Jornada.
* **Sem solução aqui:** o repositório é público. As soluções ficam num lugar privado.

## Os 9 chamados

| | 🟢 Júnior | 🟡 Pleno | 🔴 Sênior |
|---|---|---|---|
| 1 | **j1** · A gold não bate com o painel ✅ | p1 · _(Etapa B)_ | s1 · _(Etapa B)_ |
| 2 | **j2** · Apaguei metade da tabela sem querer ✅ | p2 · _(Etapa B)_ | s2 · _(Etapa B)_ |
| 3 | **j3** · O relatório ficou lento: arquivos demais ✅ | p3 · _(Etapa B)_ | s3 · _(Etapa B)_ |

Os três **Júnior** estão prontos. Os **Pleno** e **Sênior** entram na Etapa B (a disciplina
já abre com a trilha e os Júnior: o aluno chega a 7).

## Testar

```bash
make testar-cenarios            # abre, reprova, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e aplica PASTA/<c>.py (passa) e PASTA/<c>.errada*.py (falha)
```

O teste guarda e devolve o estado do aluno, e falha se o desfazer deixar sobra no lago.
