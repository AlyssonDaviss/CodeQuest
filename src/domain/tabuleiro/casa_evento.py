from ..desafio.desafio import Desafio
from ..eventos.evento import Evento
from ..progressao.recompensa import Recompensa
from .casa import Casa


class CasaEvento(Casa):
    """Casa de evento especial: aprovar o código do desafio conclui a casa."""

    def __init__(
        self,
        numero: int,
        desafio: Desafio,
        evento: Evento,
        recompensa: Recompensa | None = None,
    ) -> None:
        super().__init__(numero, desafio, recompensa)
        self._evento = evento

    @property
    def evento(self) -> Evento:
        """Evento associado à casa."""
        return self._evento

    def _tratar_aprovacao(self) -> None:
        """Não implementado."""
        ...

    def _tratar_reprovacao(self) -> None:
        """Não implementado."""
        ...
