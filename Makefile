# ==========================================================================
# Liga Sudoers - Lakehouse, Warehouses & Modern Data Platforms - atalhos
#
#   make ajuda      lista tudo
#
# Todo `make` corresponde a comandos `docker` (veja docs/comandos.md).
#
# Dois atalhos acompanham a trilha inteira:
#   make status          onde eu parei?  (os servicos e o placar de cada etapa)
#   make conferir e=N    fiz certo?      (uma etapa, item por item)
# ==========================================================================
.DEFAULT_GOAL := ajuda
SHELL := /bin/bash
DC    := docker compose
NO_JUPYTER := $(DC) exec -T jupyter

# o jupyter roda com o seu usuario (os notebooks salvos ficam seus)
export UID := $(shell id -u)
export GID := $(shell id -g)

$(shell [ -f .env ] || cp .env.example .env 2>/dev/null)
-include .env
export PORTA_MINIO PORTA_MINIO_CONSOLE PORTA_POSTGRES PORTA_JUPYTER

# --- familia de imagens (2027.1) e momento de dados da Liga (pecas comuns) ---
# Nao edite liga.mk nem checar_familia.py no curso: sao copia fiel; a sentinela
# (make testar-docs) confere o checksum. Para mudar, copie de novo de comum/.
LIGA_SERVICO_BANCO := postgres
LIGA_SERVICO_DADOS := liga-dados
LIGA_VOLUME_BANCO  := pgdata
LIGA_DB_USER       := sudoers
LIGA_DB_NAME       := liga_sudoers_dw
LIGA_CMD_MOMENTO   := $(DC) exec -T postgres psql -tAqX -U sudoers -d liga_sudoers_dw -c "SELECT nome FROM liga.momento LIMIT 1"
LIGA_CMD_CONFERIR  := bash scripts/conferir_momento.sh
include liga.mk

.PHONY: ajuda verificar subir carregar status enderecos derruba limpar logs consertar \
        diagnostico jupyter minio psql conferir progresso gabarito rodar notebooks \
        testar-trilha testar-cenarios testar-docs testar-sem-solucao testar-com-solucao \
        cenario dica cenarios

ajuda:  ## mostra esta ajuda
	@echo ""
	@echo "  Liga Sudoers - Lakehouse, Warehouses & Modern Data Platforms"
	@echo "  ---------------------------------------------------------------"
	@grep -hE '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	  | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[1m%-16s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "  Etapas do make conferir e=N: 1 o pantano, 2 ACID, 3 bronze e silver,"
	@echo "  4 esquema que muda, 5 gold, 6 incremental, 7 voltar no tempo, 8 custo,"
	@echo "  9 catalogo, 10 o desenho. Chamados do dia a dia: make cenarios"
	@echo ""

# ---------------------------------------------------------------- ambiente
verificar:   ## confere Docker, portas e memoria ANTES de subir
	@bash scripts/verificar.sh

subir: .liga.lock liga-aviso  ## sobe o lago (MinIO), o DW e o JupyterLab, e carrega o DW na primeira vez
	$(DC) up -d
	@echo "aguardando os containers ficarem prontos..."
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/carregar.sh
	@$(MAKE) --no-print-directory enderecos

carregar:    ## carrega o DW e o lago (args=--limpar apaga TUDO e refaz)
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/carregar.sh $(args)

status:      ## onde eu parei? os servicos e o placar de cada etapa
	@bash scripts/status.sh

enderecos:   ## mostra os enderecos para abrir no navegador
	@echo ""
	@echo "  JupyterLab    http://localhost:$${PORTA_JUPYTER:-9343}   (comece em trilha/01_o_pantano/README.md)"
	@echo "  Console MinIO http://localhost:$${PORTA_MINIO_CONSOLE:-9341}   (usuario: lakehouse / senha: lakehouse-senha)"
	@echo ""

derruba:     ## para os containers (MANTEM o lago, o DW e o seu trabalho)
	$(DC) down

limpar:      ## para tudo e APAGA o lago e o DW (os notebooks continuam na pasta)
	@SIM=$(SIM) bash scripts/limpar.sh

logs:        ## segue os logs de um servico (make logs s=jupyter)
	$(DC) logs -f $(s)

consertar:   ## recria os containers (NAO apaga os dados)
	$(DC) up -d --force-recreate
	@bash scripts/esperar.sh

diagnostico: ## junta tudo que o instrutor precisa para te ajudar
	@bash scripts/diagnostico.sh

# --------------------------------------------------------------- trabalho
jupyter:     ## mostra o endereco do JupyterLab
	@echo "  http://localhost:$${PORTA_JUPYTER:-9343}"

minio:       ## mostra o endereco do console do MinIO
	@echo "  http://localhost:$${PORTA_MINIO_CONSOLE:-9341}   (lakehouse / lakehouse-senha)"

psql:        ## abre o psql no Data Warehouse (saia com \q)
	@docker exec -it jornada_dados_lakehouse_postgres psql -U sudoers -d liga_sudoers_dw

rodar:       ## roda um arquivo .py seu dentro do jupyter (make rodar f=chamados/j1.py)
	@test -n "$(f)" || (echo "uso: make rodar f=caminho/do/arquivo.py" && exit 1)
	@$(NO_JUPYTER) python $(f)

# ---------------------------------------------------------------- provas
conferir:    ## fiz certo? uma etapa (e=5) ou um chamado (c=j1)
	@if [ -n "$(c)" ]; then \
	   bash scripts/cenario.sh conferir "$(c)"; \
	 else \
	   bash scripts/conferir.sh $(e); \
	 fi

progresso:   ## o seu placar na trilha
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) python -W ignore::RuntimeWarning -m liga.progresso

gabarito:    ## roda o notebook de uma etapa por voce (make gabarito e=5)
	@test -n "$(e)" || (echo "uso: make gabarito e=<numero da etapa>" && exit 1)
	@$(NO_JUPYTER) python -W ignore::RuntimeWarning -m liga.gabarito $(e)

# ---------------------------------------------------------- chamados do dia a dia
cenario:     ## abre um chamado do dia a dia (make cenario c=j1); c=0 desfaz os abertos
	@test -n "$(c)" || (echo "uso: make cenario c=j1   (c=0 desfaz os abertos; a lista: make cenarios)" && exit 1)
	@bash scripts/cenario.sh abrir "$(c)"

dica:        ## a proxima dica de um chamado (make dica c=j1)
	@test -n "$(c)" || (echo "uso: make dica c=j1" && exit 1)
	@bash scripts/cenario.sh dica "$(c)"

cenarios:    ## os chamados do dia a dia: abertos, resolvidos e as dicas vistas
	@bash scripts/cenario.sh listar

# -------------------------------------------------------------- manutencao
notebooks:   ## (manutencao) gera notebooks/*.ipynb a partir de scripts/notebooks/*.txt
	@$(NO_JUPYTER) python scripts/gerar_notebooks.py

testar-trilha: ## (manutencao) executa todos os notebooks, em ordem, e confere
	@$(NO_JUPYTER) python tests/testar_trilha.py $(args)

testar-cenarios: ## (manutencao) abre, reprova e desfaz cada chamado; s=PASTA testa tambem as solucoes
	@bash scripts/esperar.sh
	@rm -rf saida/solucoes; if [ -n "$(s)" ]; then mkdir -p saida && cp -r "$(s)" saida/solucoes; fi
	@$(NO_JUPYTER) python tests/testar_cenarios.py $(if $(s),--solucoes saida/solucoes); r=$$?; rm -rf saida/solucoes; exit $$r

testar-docs: ## (manutencao) confere docs, comandos, notebooks e a familia de imagens
	@python3 tests/conferir_docs.py
	@python3 checar_familia.py
	@$(MAKE) --no-print-directory conferir-videos

testar-sem-solucao: ## (prova) etapas e chamados reprovam sem solucao, + sentinela
	@[ "$$CI" = "true" ] || [ "$$SIM" = "1" ] || { \
	  echo ""; \
	  echo "  Este teste apaga o seu trabalho: o seu lago (as camadas Delta) e as suas respostas."; \
	  echo "  Para rodar mesmo assim: SIM=1 make testar-sem-solucao"; \
	  echo ""; exit 1; }
	@$(MAKE) --no-print-directory subir
	@$(MAKE) --no-print-directory testar-docs
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) python tests/testar_sem_solucao.py
	@$(MAKE) --no-print-directory testar-cenarios

testar-com-solucao: subir ## (prova privada) aplica as solucoes e confere (SOLUCOES=<pasta>)
	@test -n "$(SOLUCOES)" || (echo "uso: make testar-com-solucao SOLUCOES=<pasta>" && exit 1)
	@test -d "$(SOLUCOES)" || { echo "  A pasta das solucoes nao existe: $(SOLUCOES)"; exit 1; }
	@$(MAKE) --no-print-directory testar-cenarios s=$(SOLUCOES)
	@$(NO_JUPYTER) python tests/testar_trilha.py
