# Guia de Contribuição

## Padrão de commits

Todos os commits devem seguir a convenção:

`tipo(escopo): descrição`

### Tipos permitidos

- `feat`: implementação de funcionalidades.
- `fix`: correção de erros.
- `docs`: alterações na documentação.
- `refactor`: refatoração de código.
- `test`: criação ou alteração de testes.
- `style`: alterações de formatação.
- `chore`: tarefas de manutenção, atualização de dependências, configs

### Regras

1. Escrever as mensagens em português.
2. Utilizar letras minúsculas.
3. Não utilizar ponto final.
4. Escrever mensagens curtas e objetivas.
5. Utilizar o escopo para identificar o módulo afetado, quando possível.
6. Descrever o que foi realizado utilizando verbos no presente.

### Exemplos

**Corretos:**
- `feat(usuario): adiciona cadastro de usuários`
- `fix(login): corrige validação de senha`
- `docs(readme): atualiza documentação`

**Incorretos:**
- `Fiz o cadastro de usuários`
- `corrigindo bug`
- `Atualizações gerais.`


## Instruções de SETUP do projeto

Siga as instruções abaixo para configurar seu ambiente de desenvolvimento local e rodar o projeto.

### Pré-requisitos

* **[Python 3.12+](https://python.org)** (ou conforme especificado em `.python-version`)
* **[uv](https://astral.sh)** instalado na máquina

Caso ainda não tenha o `uv` instalado:

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### Preparo de ambiente e dependências

Clone o repositório e acesse a pasta do projeto:
```bash
git clone https://github.com/AlyssonDaviss/CodeQuest.git
cd CodeQuest/
```

Instale as dependências e crie o ambiente virtual automaticamente com o uv:
```bash
uv sync
```

### Adicionando dependências

Dependências de projeto:
```bash
uv add <nome-do-pacote>
```

Dependências de desenvolvimento (ex: linters, ferramentas de testes):
```bash
uv add --dev <nome_do_pacote>
```

### Execução

Execução do sistema principal:
```bash
uv run python main.py
```

Execução da suíte de testes:
```bash
uv run pytest
```

Para ativar a verificação local automática de commits padronizados:
```bash
uv run pre-commit install --hook-type commit-msg
```
