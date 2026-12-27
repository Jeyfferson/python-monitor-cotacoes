import requests


class CotacaoClientError(Exception):
    """Erro ao consultar a API externa de cotações."""


def buscar_cotacoes(url: str, timeout: int = 10) -> dict:
    try:
        resposta = requests.get(url, timeout=timeout)
        resposta.raise_for_status()
        dados = resposta.json()
    except requests.Timeout as exc:
        raise CotacaoClientError("Tempo limite esgotado ao consultar a API.") from exc
    except requests.RequestException as exc:
        raise CotacaoClientError(f"Falha de rede na consulta: {exc}") from exc
    except ValueError as exc:
        raise CotacaoClientError("Resposta da API não é um JSON válido.") from exc

    if not isinstance(dados, dict) or not dados:
        raise CotacaoClientError("Payload de cotações vazio ou inesperado.")

    return dados