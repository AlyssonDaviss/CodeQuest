from src.domain.nucleo.erros import FuncaoProibidaErro

import ast
import contextlib
import builtins
import sys
import io
import json

"""Em BUILTINS_PROIBIDOS seria bom restringir property, classmethod e staticmethod, mas aí não
daria para criar desafios de POO"""

BUILTINS_PROIBIDOS = {"exec", "eval", "compile", "exit", "quit", "globals", "locals",
"vars", "dir", "getattr", "setattr", "delattr", "hasattr",
"memoryview", "object", "type", "super", "bytearray"}

#cria o dicionário dos builtins que funcionam na sandbox
BUILTINS_PERMITIDOS = {
    name: valor
    for name, valor in vars(builtins).items()
    if name not in BUILTINS_PROIBIDOS
    }

#substituição de funções de interação com terminal
NO_OPEN = lambda *args, **kargs: None

BUILTINS_PERMITIDOS["print"] = NO_OPEN
BUILTINS_PERMITIDOS["breakpoint"] = NO_OPEN
BUILTINS_PERMITIDOS["help"] = NO_OPEN



#opção para funções proibidas se quiser informar ao jogador que são proibidas
def _bloquear(nome: str, motivo: str) -> None:

    def _funcao_bloquada(*args, **kargs):
        """*args e **kargs são apenas uma lixeira para os argumentos das funções bloquadas"""
        raise FuncaoProibidaErro(nome, motivo)
    return _funcao_bloquada


BUILTINS_PERMITIDOS["input"] = _bloquear("input", "passes os valores pelo argumento das funções ou por atribuição nas variáveis")
BUILTINS_PERMITIDOS["open"] = _bloquear("open", "navegar pela estrutura de pastas e modificar arquivos é proibido")
BUILTINS_PERMITIDOS["__import__"] = _bloquear("imort", "importações são restritas e determinadas pelo comando do desafio")


#validação de segurança no código
def _validar_ast(codigo: str) -> None:
    arvore_sintatica = ast.parse(codigo)
    for no in ast.walk(arvore_sintatica):
        if isinstance(no, ast.Attribute) and no.attr.startswith("__"):
            raise PermissionError(f"Acesso bloqueado ao atributo interno '{no.attr}'.")


def executar(dados: dict) -> dict:
    codigo_usuario : str = dados["codigo"]
    testes : list[str] = dados["testes"]
    variaveis_capturadas : list[str] = dados["variaveis_capturadas"]

    ambiente = {"__builtins__": BUILTINS_PERMITIDOS}


    #executa o código do jogador
    try:
        _validar_ast(codigo_usuario)

        """dentro do bloco with tudo que iria para o console é
        redirecionado para io.StringIO()"""
        with contextlib.redirect_stdout(io.StringIO()):
            exec(codigo_usuario, ambiente)
    except Exception as e:
        return{
            "aprovado": False,
            "motivo": "ERRO_DE_EXECUÇÃO",
            "mensagem": f"{type(e).__name__}: {e}",
            "variaveis": {}
            }

    """verifica os asserts e retorna quando não passar, mas ainda
    precisa ser melhorado para trabalhar com todos os
    asserts em simultaneo"""
    for i, teste in enumerate(teste, start=1):
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                exec(teste, ambiente)

        except AssertionError as e:
            msg = str(e) if str(e) else f"Falha no teste {i}"
            return {
                "aprovado": False,
                "motivo": "TESTE_FALHOU",
                "mensagem": msg,
                "variaveis": {}
            }

        except Exception as e:
            return {
                "aprovado": False,
                "motivo": "ERRO_DE_EXECUÇÃO",
                "mensagem": f"Erro ao avaliar teste {i}: {type(e).__name__}: {e}",
                "variaveis": {}
            }

    capturadas = {}
    for nome_var in variaveis_capturadas:
        if nome_var in ambiente:
            valor = ambiente[nome_var]





