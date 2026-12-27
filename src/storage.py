import csv
import sqlite3
from pathlib import Path


def inicializar_banco(db_path: str) -> None:
    caminho = Path(db_path)
    caminho.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(caminho) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS cotacoes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                par TEXT NOT NULL,
                valor REAL NOT NULL,
                registrado_em TEXT NOT NULL DEFAULT (datetime('now'))
            )
        """)
        conn.commit()


def salvar_cotacao(db_path: str, par: str, valor: float) -> None:
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            "INSERT INTO cotacoes (par, valor) VALUES (?, ?)",
            (par, valor),
        )
        conn.commit()


def exportar_csv(db_path: str, csv_path: str) -> None:
    destino = Path(csv_path)
    destino.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(db_path) as conn:
        linhas = conn.execute(
            "SELECT id, par, valor, registrado_em FROM cotacoes ORDER BY id DESC"
        ).fetchall()

    with destino.open("w", newline="", encoding="utf-8") as arquivo:
        writer = csv.writer(arquivo)
        writer.writerow(["id", "par", "valor", "registrado_em"])
        writer.writerows(linhas)