from ..combate.batalha import Batalha
from ..desafio.desafio import Desafio
from ..nucleo.enums.batalha import ResultadoBatalha
from ..nucleo.erros import CombateEncerradoErro
from ..progressao.recompensa import Recompensa
from .casa import Casa


class CasaBatalha(Casa):
    """Casa de combate: aprovar o código do desafio inicia a batalha.

    A casa só chama a Batalha e lê o resultado dela: quem sabe quem ganhou é a
    Batalha. A casa só fica concluída quando a batalha termina em vitória.
    """

    def __init__(
        self,
        numero: int,
        desafio: Desafio,
        batalha: Batalha,
        recompensa: Recompensa | None = None,
    ) -> None:
        super().__init__(numero, desafio, recompensa)
        self._batalha = batalha

    @property
    def batalha(self) -> Batalha:
        """Batalha associada à casa."""
        return self._batalha

    def reiniciar(self) -> None:
        """Reinicia a casa e a batalha juntas."""
        super().reiniciar()
        self._batalha.reiniciar()

    def _tratar_aprovacao(self) -> None:
        """Inicia a batalha quando o desafio foi aprovado.

        Raises:
            CombateEncerradoErro: se a casa já foi concluída.
        """
        if self.concluida:
            raise CombateEncerradoErro()
        # A vitória é decidida pela Batalha e só então conclui esta casa.
        self._batalha.iniciar()

    def _tratar_reprovacao(self) -> None:
        """Não inicia a batalha quando o desafio é reprovado."""
        # A reprovação não altera o estado da batalha nem da casa.
        # Penalidade: a definir (regra atual: refazer o desafio desde o início).
        ...

    def verificar_resultado(self) -> ResultadoBatalha:
        """Consulta o resultado da batalha e atualiza o estado da casa."""
        resultado = self.batalha.resultado

        if resultado == ResultadoBatalha.EM_ANDAMENTO:
            return resultado

        if resultado == ResultadoBatalha.VITORIA:
            self._marcar_concluida()

        elif resultado == ResultadoBatalha.DERROTA:
            # Derrota reinicia a casa e a batalha para permitir nova tentativa.
            self.reiniciar()

        return resultado
