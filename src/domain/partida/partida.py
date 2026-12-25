from ..nucleo.enums.partida import EstadoPartida, pode_transicionar
from ..personagens.player import Player
from ..tabuleiro.trilha import Trilha
from ..nucleo.erros import PartidaJaIniciadaErro, PartidaNaoEmAndamentoErro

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
        if self._estado is EstadoPartida.EM_ANDAMENTO:
            if self.trilha.o_jogo_acabou():
                self.finalizar()
                return True  # Podemos verificar esse retorno melhor
                # quando fizermos o controlador
            raise NotImplementedError
        else:
            raise ValueError("Só pode avançar partidas em andamento.")

    # Consulta
    @property
    def terminou(self) -> bool:
        # Indica se a partida chegou ao fim (finalizada ou perdida)
        raise NotImplementedError

    # Fim
    def finalizar(self) -> None:
        # Finaliza a partida
        if self._estado is EstadoPartida.EM_ANDAMENTO:
            if self.trilha.o_jogo_acabou():
                self._estado = EstadoPartida.FINALIZADA
            else:
                raise ValueError("Ainda existem casas não finalizadas.")
        else:
            raise ValueError("Só pode finalizar partidas em andamento.")
        # Trocar o ValueError por erros próprios (domain/erros) depois
