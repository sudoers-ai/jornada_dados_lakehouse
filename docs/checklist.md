# ✅ Checklist: antes de pedir ajuda

> ⬅️ [README principal](../README.md)

Rode estes, nesta ordem, antes de chamar o instrutor.

## O ambiente está no ar?

```bash
make status
```

Os **3 serviços** (minio, postgres, jupyter) têm que estar verdes. Algum parado?

```bash
make logs s=jupyter     # (ou s=minio, s=postgres) mostra o motivo
make consertar          # recria os containers sem apagar os dados
```

## O DW está carregado?

O `make status` mostra o placar. Se reclamar do DW:

```bash
make carregar
```

## A etapa não fecha?

```bash
make conferir e=N       # cada ❌ diz o que está diferente e como resolver
```

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=N` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## Quero recomeçar do zero

```bash
make limpar             # apaga o lago e o DW (os seus notebooks ficam)
make subir
```

## Juntar tudo para o instrutor

```bash
make diagnostico
```

Copie a saída e mande junto com a sua dúvida.
