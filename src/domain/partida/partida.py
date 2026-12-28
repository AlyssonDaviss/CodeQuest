from ..nucleo.enums.partida import EstadoPartida, pode_transicionar
from ..nucleo.erros import (
    CasaNaoConcluidaErro,
    PartidaIncompletaErro,
    PartidaJaIniciadaErro,
    PartidaNaoEmAndamentoErro,
)
from ..personagens.player import Player
from ..tabuleiro.trilha import Trilha


class Partida:
    def __init__(self, player: Player, trilha: Trilha, tentativas: int) -> None:
        self._player = player
        self._trilha = trilha
        self._tentativas = tentativas
        self._estado = EstadoPartida.NAO_INICIADA

    @property
    def player(self) -> Player:
        return self._player

    @property
    def trilha(self) -> Trilha:
        return self._trilha

    @property
    def estado(self) -> EstadoPartida:
        return self._estado

    @property
    def tentativas(self) -> int:
        return self._tentativas

    # Início
    def iniciar(self) -> None:
        # Inicia uma nova partida
        if not pode_transicionar(self._estado, EstadoPartida.EM_ANDAMENTO):
            raise PartidaJaIniciadaErro()
        self._estado = EstadoPartida.EM_ANDAMENTO

    # Gerência
    def perder_tentativa(self) -> None:
        # Faz o player perder uma das suas tentativas
        if self._estado is not EstadoPartida.EM_ANDAMENTO:
            raise PartidaNaoEmAndamentoErro()
        self._tentativas -= 1
        if self._tentativas == 0:
            self.perder()

    def perder(self) -> None:
        # Encerra a partida após perder todas as tentativas
        if not pode_transicionar(self._estado, EstadoPartida.PERDIDA):
            raise PartidaNaoEmAndamentoErro
        self._estado = EstadoPartida.PERDIDA

    def avancar(self) -> bool:
        # Avança de casa
        if self._estado is not EstadoPartida.EM_ANDAMENTO:
            raise PartidaNaoEmAndamentoErro()
        # Verifica o fim do jog
        if self.trilha.o_jogo_acabou():
            self.finalizar()
            return True  # Podemos verificar esse retorno melhor quando fizermos o controlador
        # Verifica se a casa pode avançar
        casa = self.trilha.casa_atual()
        if not casa.concluida:
            raise CasaNaoConcluidaErro
        # Andar
        self.trilha.avancar()
        return False

    # Consulta
    @property
    def terminou(self) -> bool:
        # Indica se a partida chegou ao fim (finalizada ou perdida)
        return self.estado is EstadoPartida.FINALIZADA or self.estado is EstadoPartida.PERDIDA

    # Fim
    def finalizar(self) -> None:
        # Finaliza a partida
        if self.estado is not EstadoPartida.EM_ANDAMENTO:
            raise PartidaNaoEmAndamentoErro
        if self.trilha.o_jogo_acabou():
            self._estado = EstadoPartida.FINALIZADA
        else:
            raise PartidaIncompletaErro
