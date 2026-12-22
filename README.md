# 🏞️ Liga Sudoers — Lakehouse, Warehouses & Modern Data Platforms
> 🗺️ **Na Jornada, este curso é «As duas cargas que se atropelam».** Você monta o lago em camadas, com transações confiáveis, para que a gold feche com o painel e a carga traga só o que mudou.
> Veja onde ele fica no [Mapa da Jornada](https://sudoers-ai.github.io/#/mapa/jornada_dados_lakehouse) e [como a Jornada funciona](https://sudoers-ai.github.io/#/como).

Um repositório **autocontido**: tudo roda em Docker, com `make`, numa máquina de 8 GB. Você
não instala nada na sua máquina — nem Spark, nem Delta, nem banco. O passo a passo inteiro
está aqui.

> **A história.** O data lake da Liga virou um pântano: duas cargas rodaram ao mesmo tempo e
> o relatório leu metade de cada uma. Nesta disciplina você reconstrói o lago como um
> **lakehouse**: camadas bronze, silver e gold em **Delta Lake**, com ACID, evolução de
> esquema, carga incremental, viagem no tempo, catálogo e governança — e o painel da Liga
> passa a bater, sempre.

## O que sobe

| Serviço | Para quê |
|---|---|
| **dados da Liga** | o momento `v1-padrao-2026-09`, congelado e imutável: os mesmos dados em todas as disciplinas |
| **MinIO** | o armazenamento de objetos: onde vive o lago (as camadas Delta) |
| **PostgreSQL** | o Data Warehouse (DW): os números **oficiais** do painel, que a sua gold tem que bater |
| **JupyterLab** | onde você trabalha, com um motor leve de Delta Lake (delta-rs) e DuckDB |

Nada de cluster: o Delta Lake roda num motor local, que cabe em 8 GB.

## Antes de começar

- **Docker** instalado e aberto. No Windows, siga o [guia com WSL2](docs/windows.md) primeiro.
- Um terminal na pasta deste repositório.
- Cerca de **8 GB de RAM** livres e **~6 GB de disco** (as ferramentas prontas da Jornada e os dados da Liga).

## Instalar

Você vai precisar do Docker aberto. Só isso.

```bash
make verificar     # confere Docker, portas (9340-9343) e memória
make instalar      # baixa as ferramentas prontas da Jornada (só na primeira vez; depois ficam guardadas no seu computador)
make subir         # liga tudo e deixa o ambiente pronto com os dados da Liga
```

Ao terminar, `make subir` mostra os endereços. Abra o **JupyterLab** e comece a trilha.
Voltando depois? `make status` mostra onde você parou.

> Dica: se um dia aparecer "há versão nova", é porque a Jornada melhorou as ferramentas.
> Enquanto você estiver no meio de um desafio, nada muda. Quando quiser atualizar, feche os
> desafios abertos e rode `make atualizar`.

## A trilha (10 etapas)

Cada etapa tem um notebook em `notebooks/` e um roteiro em `trilha/`. A prova de cada uma é
`make conferir e=N`: ela olha o estado do lago e do DW, não o que você digitou.

| # | Etapa | Roteiro |
|---|---|---|
| 1 | O pântano | [trilha/01_o_pantano](trilha/01_o_pantano/README.md) |
| 2 | A tabela com ACID | [trilha/02_a_tabela_com_acid](trilha/02_a_tabela_com_acid/README.md) |
| 3 | Bronze e silver | [trilha/03_bronze_e_silver](trilha/03_bronze_e_silver/README.md) |
| 4 | Esquema que muda | [trilha/04_esquema_que_muda](trilha/04_esquema_que_muda/README.md) |
| 5 | Gold | [trilha/05_gold](trilha/05_gold/README.md) |
| 6 | Carga incremental | [trilha/06_carga_incremental](trilha/06_carga_incremental/README.md) |
| 7 | Voltar no tempo | [trilha/07_voltar_no_tempo](trilha/07_voltar_no_tempo/README.md) |
| 8 | Custo e desempenho | [trilha/08_custo_e_desempenho](trilha/08_custo_e_desempenho/README.md) |
| 9 | Catálogo e documentos para RAG | [trilha/09_catalogo_e_documentos](trilha/09_catalogo_e_documentos/README.md) |
| 10 | O desenho | [trilha/10_o_desenho](trilha/10_o_desenho/README.md) |

Comece em **[trilha/01_o_pantano/README.md](trilha/01_o_pantano/README.md)**.

## Recursos complementares

As aulas do canal [@TalkSudoers](https://www.youtube.com/@TalkSudoers) acompanham a Jornada em
vídeo. Cada etapa mostra as aulas da sua; aqui ficam os cortes de apoio e as aulas para aprofundar.

<!-- videos:inicio apoio -->
## 📚 Material de apoio

Cortes rápidos que ajudam no dia a dia.

**Lakehouse, ELT e modelagem**

- [ETL ou ELT? A escolha certa faz diferença!](https://www.youtube.com/shorts/mx1U1QcI9pk)
- [Dado não estruturado também tem valor](https://www.youtube.com/shorts/xqwtyWzLCPk)
- [Data Mesh não é só uma moda](https://www.youtube.com/shorts/NBCD5AgqPBs)
- [Modelagem Dimensional  Contexto e Evolução dos Dados](https://www.youtube.com/shorts/Pa35qsl8qfw)
<!-- videos:fim apoio -->

## Os chamados do dia a dia

Terminou a trilha? Os [chamados](cenarios/README.md) são problemas de verdade no seu
ambiente: `make cenarios` lista; `make cenario c=j1` abre o primeiro.

## Os comandos

| Comando | O que faz |
|---|---|
| `make subir` | sobe tudo e carrega o DW |
| `make status` | onde eu parei? (serviços e placar) |
| `make conferir e=N` | a prova de uma etapa |
| `make gabarito e=N` | roda o notebook da etapa por você |
| `make progresso` | o seu placar na trilha |
| `make cenario c=j1` | abre um chamado do dia a dia |
| `make derruba` | para os containers (mantém os dados) |
| `make limpar` | apaga o lago e o DW (os notebooks ficam) |

A lista completa: `make ajuda`. O que cada `make` faz em `docker`: [docs/comandos.md](docs/comandos.md).

## Se travar

[docs/faq.md](docs/faq.md) tem os tropeços comuns. Termos novos: [docs/glossario.md](docs/glossario.md).
Um resumo do que conferir antes de pedir ajuda: [docs/checklist.md](docs/checklist.md).

<!-- videos:inicio aprofundar -->
## Para aprofundar

Aulas e artigos mais longos, para quem quer ir além da trilha.

**Processamento massivo paralelo**

- [Um pouco sobre processamento massivo paralelo](https://medium.com/@aquino.vale/um-pouco-sobre-processamento-massivo-paralelo-5111ea82dfce) — artigo

**A forma do conhecimento**

- [Capítulo 4 — A Forma do Conhecimento: Da Tábua de Argila ao Data Vault](https://medium.com/@aquino.vale/cap%C3%ADtulo-4-a-forma-do-conhecimento-da-t%C3%A1bua-de-argila-ao-data-vault-7ab29ea18c50) — artigo

**Por que modelar**

- [A importância da modelagem](https://medium.com/@aquino.vale/a-import%C3%A2ncia-da-modelagem-359a7df80d80) — artigo

🇬🇧 Desafio Bilíngue: leia este artigo em inglês e converse sobre ele com o Cogno, em inglês, para ganhar a insígnia Bilíngue.

- [Why a Data Mart?](https://medium.com/@aquino.vale/why-a-data-mart-9fc79c5e6d60)
<!-- videos:fim aprofundar -->
