from abc import ABC, abstractmethod

from domain.desafio.desafio import Desafio


# Acho que é bom Acao ser uma classe abstrata
class Acao(ABC):
    """
    Classe abstrata para ações
    """

    def __init__(self, desbloquada: bool, desafio: Desafio):
        self.deesbloqueada = desbloquada
        self.desafio = desafio

    @abstractmethod
    def executar(self):
        pass
