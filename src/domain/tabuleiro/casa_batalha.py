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
        return self._batalha

    def reiniciar(self) -> None:
        """Reinicia a casa e a batalha juntas."""
        super().reiniciar()
        self._batalha.reiniciar()  # a Batalha precisa ter esse método

    # Trabalha em cima do resultado do desafio
    def _tratar_aprovacao(self) -> None:
        # Antes de tudo: se a casa já foi concluída, lançar CombateEncerradoErro.
        # O código foi aprovado: começa a batalha.
        # Implementar a Batalha primeiro (ela decide como o "iniciar" se chama).
        # NÃO marcar a casa como concluída aqui: quem conclui é o resultado da batalha.
        if self.concluida:
            raise CombateEncerradoErro()
        self._batalha.iniciar()  # nome provisório: troque pelo que o COM-06 definir

    def _tratar_reprovacao(self) -> None:
        # Antes de tudo: se a casa já foi concluída, lançar CombateEncerradoErro.
        # Reprovado antes da batalha: a batalha não começa.
        # Penalidade: a definir (regra atual: refazer o desafio desde o início).
        # Não olhar o resultado da batalha aqui: ela nem começou.
        ...

    # Trabalha em cima do resultado da batalha
    def verificar_resultado(self) -> ResultadoBatalha:
        # Ler o resultado que a BATALHA deu.
        # depois de implementar substitua os raises por return resultado
        resultado = self.batalha.resultado

        # Se ainda está em andamento: não fazer nada.
        if resultado == ResultadoBatalha.EM_ANDAMENTO:
            return resultado

        # Se o inimigo foi derrotado: marcar a casa como concluída.
        if resultado == ResultadoBatalha.VITORIA:
            self._marcar_concluida()

        # Se o jogador perdeu: reiniciar a casa (e a batalha, via reiniciar()).
        elif resultado == ResultadoBatalha.DERROTA:
            self.reiniciar()

        return resultado
