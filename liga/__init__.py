# -*- coding: utf-8 -*-
"""Atalhos que os notebooks da trilha importam:

    from liga import lago, sql, responder, conferir, progresso
"""
from liga import lago
from liga.banco import sql, executar
from liga.resposta import responder, minha_resposta
from liga.conferir import conferir
from liga.progresso import progresso

__all__ = ["lago", "sql", "executar", "responder", "minha_resposta", "conferir", "progresso"]
