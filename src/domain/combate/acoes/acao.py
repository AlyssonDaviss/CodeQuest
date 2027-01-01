from abc import ABC, abstractmethod

from domain.desafio.desafio import Desafio


class Acao(ABC):
    """Contrato abstrato para uma ação de combate."""

    def __init__(self, nome: str, desafio: Desafio, desbloqueada: bool = False) -> None:
        self._nome = nome
        self._desafio = desafio
        self._desbloqueada = desbloqueada

    @property
    def nome(self):
        """Nome usado para identificar a ação."""
        return self._nome

    @property
    def desafio(self):
        """Desafio associado à ação."""
        return self._desafio

    @property
    def desbloqueada(self):
        """Indica se a ação está disponível ao personagem."""
        return self._desbloqueada

    @abstractmethod
    def executar(self):
        """Método abstrato que executa a ação correspondente."""
        pass

class Execultar(ABC):
    """Contrato abstrato reservado à execução de ações."""
    pass

