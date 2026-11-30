# Guia de Contribuição CodeQuest

Siga as instruções abaixo para configurar seu ambiente de desenvolvimento local.

## Pré-requisitos

* **[Python 3.12+](https://python.org)** (ou conforme especificado em `.python-version`)
* **[uv](https://astral.sh)** instalado na máquina

Caso ainda não tenha o `uv` instalado:

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

## Preparo de ambiente e dependências

Clone o repositório e acesse a pasta do projeto:
```bash
git clone https://github.com/AlyssonDaviss/CodeQuest.git
cd CodeQuest/
```

Instale as dependências e crie o ambiente virtual automaticamente com o uv:
```bash
uv sync
```

## Adicionando dependências

Dependências de projeto:
```bash
uv add <nome-do-pacote>
```

Dependências de desenvolvimento (ex: linters, ferramentas de testes):
```bash
uv add --dev <nome_do_pacote>
```

## Execução

Execução do sistema principal:
```bash
uv run python main.py
```

Execução da suíte de testes:
```bash
uv run pytest
```
