from ..desafio.desafio import Desafio
from ..progressao.recompensa import Recompensa
from .casa import Casa


class CasaComum(Casa):
    """Casa só de ensino, sem batalha: conclui quando o desafio é aprovado."""

    def __init__(
        self, numero: int, desafio: Desafio, recompensa: Recompensa | None = None
    ) -> None:
        super().__init__(numero, desafio, recompensa)

    def _tratar_aprovacao(self) -> None:
        """Marca a casa como concluída após a aprovação."""
        self._marcar_concluida()

    def _tratar_reprovacao(self) -> None:
        """Sem penalidade: o jogador apenas tenta de novo."""
