from ..personagens.personagem import Personagem
from .acoes.acao import Acao


class Turno:
    """Registra o personagem, a ação e o resultado de uma jogada."""

    def __init__(self, autor: Personagem, acao: Acao, resultado: str) -> None:
        self._autor = autor
        self._acao = acao
        self._resultado = resultado

    @property
    def autor(self):
        """Personagem que realizou o turno."""
        return self._autor

    @property
    def acao(self):
        """Ação usada no turno."""
        return self._acao

    @property
    def resultado(self):
        """Descrição do resultado produzido pelo turno."""
        return self._resultado
