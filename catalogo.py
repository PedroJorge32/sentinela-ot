"""Catálogo de eventos: tudo que acontece no Sentinela fica registrado aqui."""
import sqlite3
from datetime import datetime

ARQUIVO_BANCO = "eventos.db"


def criar_tabela():
    with sqlite3.connect(ARQUIVO_BANCO) as conexao:
        conexao.execute("""
            CREATE TABLE IF NOT EXISTS eventos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                quando TEXT NOT NULL,
                origem TEXT NOT NULL,
                tipo TEXT NOT NULL,
                severidade TEXT NOT NULL,
                detalhe TEXT NOT NULL
            )
        """)


def registrar_evento(origem, tipo, severidade, detalhe):
    quando = datetime.now().isoformat(timespec="seconds")
    with sqlite3.connect(ARQUIVO_BANCO) as conexao:
        conexao.execute(
            "INSERT INTO eventos (quando, origem, tipo, severidade, detalhe) VALUES (?, ?, ?, ?, ?)",
            (quando, origem, tipo, severidade, detalhe),
        )


def listar_eventos(limite=20):
    with sqlite3.connect(ARQUIVO_BANCO) as conexao:
        return conexao.execute(
            "SELECT quando, origem, tipo, severidade, detalhe FROM eventos ORDER BY id DESC LIMIT ?",
            (limite,),
        ).fetchall()