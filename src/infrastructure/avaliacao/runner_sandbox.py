from src.domain.nucleo.erros import FuncaoProibidaErro

import ast
import contextlib
import builtins
import sys
import io
import json

"""Em BUILTINS_PROIBIDOS seria bom restringir property, classmethod e staticmethod, mas aí não
daria para criar desafios de POO"""

BUILTINS_PROIBIDOS = {"__import__", "exec", "eval", "compile", "exit", "quit", "globals", "locals",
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

BUILTINS_PERMITIDOS[print] = NO_OPEN
BUILTINS_PERMITIDOS[breakpoint] = NO_OPEN
BUILTINS_PERMITIDOS[help] = NO_OPEN



#opção para funções proibidas se quiser informar ao jogador que são proibidas
def _bloquear(nome: str, motivo: str) -> None:

    def _funcao_bloquada(*args, **kargs):
        """*args e **kargs são apenas uma lixeira para os argumentos das funções bloquadas"""
        raise FuncaoProibidaErro(nome, motivo)
    return _funcao_bloquada


BUILTINS_PERMITIDOS["input"] = _bloquear("input", "passes os valores pelo argumento das funções ou por atribuição nas variáveis")
BUILTINS_PERMITIDOS["open"] = _bloquear("open", "navegar pela estrutura de pastas e modificar arquivos é proibido")








