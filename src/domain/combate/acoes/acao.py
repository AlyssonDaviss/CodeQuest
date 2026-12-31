from abc import ABC, abstractmethod

from domain.desafio.desafio import Desafio


# Acho que é bom Acao ser uma classe abstrata -> É pq ex atacar e defender vão usar esse contrato kk.
class Acao(ABC):
    """
    Classe abstrata para ações
    """

    def __init__(self, nome: str, desafio: Desafio, desbloqueada: bool = False) -> None:
        self._nome = nome
        self._desafio = desafio
        self._desbloqueada = desbloqueada

    @property
    def nome(self):
        return self._nome

    @property
    def desafio(self):
        return self._desafio

    @property
    def desbloqueada(self):
        return self._desbloqueada

    @abstractmethod
    def executar(self):
        pass

class Execultar(ABC):
    """
    Execulta a ação correspondente.
    """
    pass

