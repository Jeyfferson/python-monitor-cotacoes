import logging
from src.client import CotacaoClientError, buscar_cotacoes
from src.config import ALERTA_USD_MAX, API_URL, DB_PATH, TIMEOUT_SECONDS
from src.storage import exportar_csv, inicializar_banco, salvar_cotacao

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)


def executar() -> None:
    inicializar_banco(DB_PATH)

    try:
        dados = buscar_cotacoes(API_URL, timeout=TIMEOUT_SECONDS)
    except CotacaoClientError as erro:
        logging.error(str(erro))
        return

    for chave, info in dados.items():
        try:
            valor = float(info["bid"])
        except (KeyError, TypeError, ValueError):
            logging.warning("Registro ignorado por formato inválido: %s", chave)
            continue

        salvar_cotacao(DB_PATH, chave, valor)
        logging.info("%s: R$ %.4f", chave, valor)

        if chave == "USDBRL" and valor >= ALERTA_USD_MAX:
            logging.warning("ALERTA: %s atingiu R$ %.4f (>= %.2f)", chave, valor, ALERTA_USD_MAX)

    exportar_csv(DB_PATH, "data/historico_cotacoes.csv")
    logging.info("Histórico exportado para data/historico_cotacoes.csv")


if __name__ == "__main__":
    executar()