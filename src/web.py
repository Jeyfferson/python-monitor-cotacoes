from flask import Flask, jsonify, render_template, send_file
from src.config import ALERTA_USD_MAX, API_URL, DB_PATH, TIMEOUT_SECONDS
from src.client import CotacaoClientError, buscar_cotacoes
from src.storage import exportar_csv, inicializar_banco, salvar_cotacao
import sqlite3

app = Flask(__name__, template_folder="../templates")


def ler_historico(limite: int = 20) -> list[dict]:
    inicializar_banco(DB_PATH)
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT par, valor, registrado_em FROM cotacoes ORDER BY id DESC LIMIT ?",
            (limite,),
        ).fetchall()
    return [dict(r) for r in rows]


@app.get("/")
def home():
    historico = ler_historico(12)
    return render_template("index.html", historico=historico, alerta_usd=ALERTA_USD_MAX)


@app.post("/api/scan")
def scan():
    inicializar_banco(DB_PATH)
    try:
        dados = buscar_cotacoes(API_URL, timeout=TIMEOUT_SECONDS)
    except CotacaoClientError as erro:
        return jsonify({"ok": False, "erro": str(erro)}), 502

    salvos = []
    for par, info in dados.items():
        try:
            valor = float(info["bid"])
        except (KeyError, TypeError, ValueError):
            continue
        salvar_cotacao(DB_PATH, par, valor)
        salvos.append({"par": par, "valor": valor})

    exportar_csv(DB_PATH, "data/historico_cotacoes.csv")
    return jsonify({"ok": True, "cotacoes": salvos, "historico": ler_historico(12)})


@app.get("/api/export.csv")
def export_csv():
    exportar_csv(DB_PATH, "data/historico_cotacoes.csv")
    return send_file("../data/historico_cotacoes.csv", as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)