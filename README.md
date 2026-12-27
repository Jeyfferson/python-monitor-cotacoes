# Monitor de Cotações (Python + Flask + SQLite)

Monitor de câmbio modular em Python que consulta cotações em API externa, regista histórico em SQLite, exporta CSV, dispara alertas configuráveis e inclui um mini monitor web em Flask com botão de escaneamento manual e destaque visual para **USD acima de R$ 6,00**.

## Funcionalidades

- **Coleta resiliente:** consulta HTTP com `timeout`, validação de payload e tratamento de erros customizado (`CotacaoClientError`).
- **Persistência e exportação:** grava histórico em SQLite (`data/cotacoes.db`) e gera CSV (`data/historico_cotacoes.csv`).
- **Execução em linha de comandos (CLI):** ideal para testes rápidos ou agendamento (Agendador de Tarefas / GitHub Actions).
- **Mini monitor web (Flask):**
  - Botão **Escanear cotações** (`POST /api/scan`) com estado de carregamento e atualização dinâmica da tabela.
  - Destaque visual em vermelho (e badge de alerta) quando `USDBRL` ultrapassa o limite configurado (`ALERTA_USD_MAX`, padrão `6.00`).
  - Download direto do histórico em CSV (`/api/export.csv`).

## Estrutura do projeto

```text
python-monitor-cotacoes/
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
├── data/                # Gerado em execução (ignorado pelo Git)
├── src/
│   ├── __init__.py
│   ├── config.py        # Variáveis de ambiente e limites
│   ├── client.py        # Cliente HTTP com timeout e exceções
│   ├── storage.py       # SQLite e exportação CSV
│   ├── monitor.py       # Execução via CLI e logs
│   └── web.py           # Aplicação Flask e endpoints JSON/CSV
└── templates/
    └── index.html       # Interface do mini monitor
