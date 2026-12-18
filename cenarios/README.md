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
* **O repositório não sabe de tokens.** O relógio, o preço das dicas e os tokens de conhecimento são da Jornada.
* **Sem solução aqui:** o repositório é público. As soluções ficam num lugar privado.

## Os 9 chamados

| | 🟢 Júnior | 🟡 Pleno | 🔴 Sênior |
|---|---|---|---|
| 1 | **j1** · A gold não bate com o painel ✅ | **p1** · A origem ganhou uma coluna, e a carga parou ✅ | **s1** · O armazenamento dobrou, e os dados não ✅ |
| 2 | **j2** · Apaguei metade da tabela sem querer ✅ | **p2** · Entrou lixo na camada limpa ✅ | **s2** · A carga da gold reprocessa a noite inteira ✅ |
| 3 | **j3** · O relatório ficou lento: arquivos demais ✅ | **p3** · O pedido corrigido virou dois no lago ✅ | **s3** · A consulta por estado varre a tabela inteira ✅ |

Os nove chamados estão prontos. O **Júnior** pede diagnóstico simples (etapas 5, 7 e 8); o
**Pleno** pede o diagnóstico da causa (evolução de esquema, contrato na promoção, upsert); o
**Sênior** pede uma decisão com trade-off medido (liberar espaço, carga incremental, partição).

## Testar

```bash
make testar-cenarios            # abre, reprova, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e aplica PASTA/<c>.py (passa) e PASTA/<c>.errada*.py (falha)
```

O teste guarda e devolve o estado do aluno, e falha se o desfazer deixar sobra no lago.
