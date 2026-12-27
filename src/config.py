import os
from dotenv import load_dotenv

load_dotenv()

API_URL = os.getenv("COTACAO_API_URL", "https://economia.awesomeapi.com.br/json/last/USD-BRL,EUR-BRL")
ALERTA_USD_MAX = float(os.getenv("ALERTA_USD_MAX", "6.00"))
DB_PATH = os.getenv("DB_PATH", "data/cotacoes.db")
TIMEOUT_SECONDS = int(os.getenv("TIMEOUT_SECONDS", "10"))