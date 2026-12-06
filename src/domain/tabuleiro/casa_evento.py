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
        return self._evento

    # Trabalha em cima do resultado do desafio
    def _tratar_aprovacao(self) -> None:
        # Antes de tudo: se a casa já foi concluída, lançar EventoEncerradoErro.
        # Diferente da casa de batalha, aqui a aprovação conclui a casa:
        # chamar self._marcar_concluida().
        ...

    def _tratar_reprovacao(self) -> None:
        # Antes de tudo: se a casa já foi concluída, lançar EventoEncerradoErro.
        # Penalidade: a definir (regra atual: refazer o desafio desde o início).
        ...
