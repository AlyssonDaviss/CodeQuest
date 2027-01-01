import ast
import builtins
import contextlib
import io
from collections.abc import Callable
from typing import Any

from domain.nucleo.erros import FuncaoProibidaErro

"""Em BUILTINS_PROIBIDOS seria bom restringir property, classmethod e staticmethod, mas aí não
daria para criar desafios de POO"""

BUILTINS_PROIBIDOS = {
    "exec",
    "eval",
    "compile",
    "exit",
    "quit",
    "globals",
    "locals",
    "vars",
    "dir",
    "getattr",
    "setattr",
    "delattr",
    "hasattr",
    "memoryview",
    "object",
    "type",
    "super",
    "bytearray",
}

BUILTINS_PERMITIDOS = {
    name: valor
    for name, valor in vars(builtins).items()
    if name not in BUILTINS_PROIBIDOS
}


# Substituição de funções de interação com terminal
def NO_OPEN(*args, **kargs) -> None:
    """Substitui funções de terminal que não devem produzir saída."""
    return None


BUILTINS_PERMITIDOS["print"] = NO_OPEN
BUILTINS_PERMITIDOS["breakpoint"] = NO_OPEN
BUILTINS_PERMITIDOS["help"] = NO_OPEN


# Opção para informar ao jogador que uma função está proibida
def _bloquear(nome: str, motivo: str) -> Callable[..., Any]:
    """Cria uma função que bloqueia o uso de um recurso proibido."""

    def _funcao_bloquada(*args, **kargs):
        """Lança um erro ao tentar usar a função bloqueada."""
        raise FuncaoProibidaErro(nome, motivo)

    return _funcao_bloquada


BUILTINS_PERMITIDOS["input"] = _bloquear(
    "input",
    "passes os valores pelo argumento das funções ou por atribuição nas variáveis",
)
BUILTINS_PERMITIDOS["open"] = _bloquear(
    "open", "navegar pela estrutura de pastas e modificar arquivos é proibido"
)
BUILTINS_PERMITIDOS["__import__"] = _bloquear(
    "imort", "importações são restritas e determinadas pelo comando do desafio"
)


# Validação de segurança no código
def _validar_ast(codigo: str) -> None:
    """Verifica atributos internos não permitidos na árvore de sintaxe."""
    arvore_sintatica = ast.parse(codigo)
    for no in ast.walk(arvore_sintatica):
        if isinstance(no, ast.Attribute) and no.attr.startswith("__"):
            raise PermissionError(f"Acesso bloqueado ao atributo interno '{no.attr}'.")


def executar(dados: dict) -> dict:
    """Executa o código e os testes informados dentro da sandbox.

    Retorna um dicionário com aprovação, motivo, mensagem e variáveis capturadas.
    """
    codigo_usuario: str = dados["codigo"]
    testes: list[str] = dados["testes"]
    variaveis_capturadas: list[str] = dados["variaveis_capturadas"]

    ambiente = {"__builtins__": BUILTINS_PERMITIDOS}

    try:
        _validar_ast(codigo_usuario)

        """dentro do bloco with tudo que iria para o console é
        redirecionado para io.StringIO()"""
        # A saída do código não pode aparecer diretamente no terminal da aplicação.
        with contextlib.redirect_stdout(io.StringIO()):
            exec(codigo_usuario, ambiente)

        return {
            "aprovado": True,
            "motivo": "SEM_ERROS",
            "mensagem": "Parabéns",
            "variaveis": variaveis_capturadas,
        }
    except Exception as e:
        return {
            "aprovado": False,
            "motivo": "ERRO_DE_EXECUÇÃO",
            "mensagem": f"{type(e).__name__}: {e}",
            "variaveis": variaveis_capturadas,
        }

    # verifica os asserts e retorna quando não passar, mas ainda
    # precisa ser melhorado para trabalhar com todos os
    # asserts em simultaneo
    for i, teste in enumerate(testes, start=1):
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                exec(teste, ambiente)

            return {
                "aprovado": True,
                "motivo": "SEM_ERROS",
                "mensagem": "Parabéns",
                "variaveis": variaveis_capturadas,
            }
        except AssertionError as e:
            msg = str(e) if str(e) else f"Falha no teste {i}"
            return {
                "aprovado": False,
                "motivo": "TESTE_FALHOU",
                "mensagem": msg,
                "variaveis": variaveis_capturadas,
            }

        except Exception as e:
            return {
                "aprovado": False,
                "motivo": "ERRO_DE_EXECUÇÃO",
                "mensagem": f"Erro ao avaliar teste {i}: {type(e).__name__}: {e}",
                "variaveis": variaveis_capturadas,
            }

    capturadas = {}
    for nome_var in variaveis_capturadas:
        if nome_var in ambiente:
            valor = ambiente[nome_var]
            capturadas[nome_var] = valor
