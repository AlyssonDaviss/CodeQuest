from ..personagens.personagem import Personagem
from .acoes.acao import Acao


class Turno:
    def __init__(self, autor: Personagem, acao: Acao, resultado: str) -> None:
        self._autor = autor
        self._acao = acao
        self._resultado = resultado

    @property
    def autor(self):
        return self._autor

    @property
    def acao(self):
        return self._acao

    @property
    def resultado(self):
        return self._resultado
