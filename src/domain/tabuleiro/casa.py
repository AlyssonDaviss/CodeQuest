from abc import ABC, abstractmethod

from domain.progressao.recompensa import Recompensa


class Casa(ABC):
    """Unidade da região, com um desafio de programação."""

    def __init__(
        self, numero: int, desafio, recompensa: Recompensa | None = None
    ) -> None:
        self._numero = numero
        self._desafio = desafio
        self._recompensa = recompensa
        self._concluida = False
        self._recompensa_coletada = False

    @property
    def numero(self) -> int:
        """Posição numérica da casa na região."""
        return self._numero

    @property
    def desafio(self):
        """Desafio de programação associado à casa."""
        return self._desafio

    @property
    def concluida(self) -> bool:
        """Indica se a casa já foi concluída."""
        return self._concluida

    def registrar_resultado(self, aprovado: bool) -> None:
        """Repassa o resultado do código do desafio ao gancho correspondente."""
        if aprovado:
            self._tratar_aprovacao()
        else:
            self._tratar_reprovacao()

    def reiniciar(self) -> None:
        """Volta a casa ao estado de não concluída."""
        self._concluida = False

    @abstractmethod
    def _tratar_aprovacao(self) -> None:
        """O que acontece quando o código do desafio é aprovado."""

    @abstractmethod
    def _tratar_reprovacao(self) -> None:
        """O que acontece quando o código do desafio é reprovado."""

    def _marcar_concluida(self) -> None:
        """Marca a casa como concluída."""
        self._concluida = True

    def coletar_recompensa(self) -> Recompensa | None:
        """Entrega a recompensa uma única vez, e só se a casa estiver concluída."""
        if not self._concluida or self._recompensa_coletada:
            return None
        self._recompensa_coletada = True
        return self._recompensa
