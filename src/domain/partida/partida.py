from ..nucleo.enums.partida import EstadoPartida, pode_transicionar
from ..nucleo.enums.batalha import ResultadoBatalha
from ..nucleo.erros import (
    CasaNaoConcluidaErro,
    PartidaIncompletaErro,
    PartidaJaIniciadaErro,
    PartidaNaoEmAndamentoErro,
    CasaSemBatalhaErro,
)
from ..personagens.player import Player
from ..tabuleiro.trilha import Trilha
from ..tabuleiro.casa_batalha import CasaBatalha


class Partida:
    """Coordena o estado e o avanço de uma partida pela trilha."""

    def __init__(self, player: Player, trilha: Trilha, tentativas: int) -> None:
        self._player = player
        self._trilha = trilha
        self._tentativas = tentativas
        self._estado = EstadoPartida.NAO_INICIADA

    @property
    def player(self) -> Player:
        """Jogador vinculado à partida."""
        return self._player

    @property
    def trilha(self) -> Trilha:
        """Trilha percorrida pelo jogador."""
        return self._trilha

    @property
    def estado(self) -> EstadoPartida:
        """Estado atual da partida."""
        return self._estado

    @property
    def tentativas(self) -> int:
        """Quantidade de tentativas restantes."""
        return self._tentativas

    # Início
    def iniciar(self) -> None:
        """Inicia uma partida ainda não iniciada.

        Raises:
            PartidaJaIniciadaErro: se a partida já foi iniciada.
        """
        if not pode_transicionar(self._estado, EstadoPartida.EM_ANDAMENTO):
            raise PartidaJaIniciadaErro()
        self._estado = EstadoPartida.EM_ANDAMENTO

    # Gerência
    def perder_tentativa(self) -> None:
        """Remove uma tentativa e perde a partida ao esgotá-las.

        Raises:
            PartidaNaoEmAndamentoErro: se a partida não está em andamento.
        """
        if self._estado is not EstadoPartida.EM_ANDAMENTO:
            raise PartidaNaoEmAndamentoErro()
        self._tentativas -= 1
        # Esgotar a última tentativa encerra a partida por derrota.
        if self._tentativas == 0:
            self.perder()

    def perder(self) -> None:
        """Altera a partida para o estado perdida.

        Raises:
            PartidaNaoEmAndamentoErro: se a transição não é permitida.
        """
        if not pode_transicionar(self._estado, EstadoPartida.PERDIDA):
            raise PartidaNaoEmAndamentoErro
        self._estado = EstadoPartida.PERDIDA

    def avancar(self) -> bool:
        """Avança da casa atual ou finaliza a partida ao chegar ao fim.

        Raises:
            PartidaNaoEmAndamentoErro: se a partida não está em andamento.
            CasaNaoConcluidaErro: se a casa atual não foi concluída.
        """
        if self._estado is not EstadoPartida.EM_ANDAMENTO:
            raise PartidaNaoEmAndamentoErro()
        if self.trilha.o_jogo_acabou():
            self.finalizar()
            return True  # Podemos verificar esse retorno melhor quando fizermos o controlador
        casa = self.trilha.casa_atual()
        # A casa precisa ser concluída antes que o avanço seja permitido.
        if not casa.concluida:
            raise CasaNaoConcluidaErro
        self.trilha.avancar()
        return False

    def verificar_batalha(self) -> ResultadoBatalha:
        """Lê o resultado da batalha da casa atual e cobra a derrota.

        Returns:
            O resultado informado pela casa: em andamento, vitória ou derrota.

        Raises:
            PartidaNaoEmAndamentoErro: se a partida não está em andamento.
            CasaSemBatalhaErro: se a casa atual não é de batalha.
        """
        if self._estado is not EstadoPartida.EM_ANDAMENTO:
            raise PartidaNaoEmAndamentoErro()
        casa = self.trilha.casa_atual()
        if not isinstance(casa, CasaBatalha):
            raise CasaSemBatalhaErro()
        resultado = casa.verificar_resultado()
        # Só a derrota custa uma tentativa.
        if resultado == ResultadoBatalha.DERROTA:
            self.perder_tentativa()
        return resultado

    # Consulta
    @property
    def terminou(self) -> bool:
        """Indica se a partida foi finalizada ou perdida."""
        return self.estado is EstadoPartida.FINALIZADA or self.estado is EstadoPartida.PERDIDA

    # Fim
    def finalizar(self) -> None:
        """Finaliza a partida ao concluir toda a trilha.

        Raises:
            PartidaNaoEmAndamentoErro: se a partida não está em andamento.
            PartidaIncompletaErro: se a trilha ainda possui casas pendentes.
        """
        if self.estado is not EstadoPartida.EM_ANDAMENTO:
            raise PartidaNaoEmAndamentoErro
        if self.trilha.o_jogo_acabou():
            self._estado = EstadoPartida.FINALIZADA
        else:
            raise PartidaIncompletaErro
