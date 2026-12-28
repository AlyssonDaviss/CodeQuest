from unittest.mock import MagicMock

import pytest

from domain.nucleo.enums.partida import EstadoPartida
from domain.nucleo.erros import PartidaIncompletaErro, PartidaNaoEmAndamentoErro
from domain.partida.partida import Partida


def criar_partida() -> Partida:
    return Partida(player=MagicMock(), trilha=MagicMock(), tentativas=3)


def test_finalizar_com_jogo_acabado_muda_para_finalizada():
    partida = criar_partida()
    partida.iniciar()
    partida.trilha.o_jogo_acabou.return_value = True

    partida.finalizar()

    assert partida.estado is EstadoPartida.FINALIZADA
    assert partida.terminou is True


def test_finalizar_com_jogo_incompleto_levanta_erro():
    partida = criar_partida()
    partida.iniciar()
    partida.trilha.o_jogo_acabou.return_value = False

    with pytest.raises(PartidaIncompletaErro):
        partida.finalizar()

    assert partida.estado is EstadoPartida.EM_ANDAMENTO
    assert partida.terminou is False


def test_finalizar_sem_iniciar_levanta_erro():
    partida = criar_partida()

    with pytest.raises(PartidaNaoEmAndamentoErro):
        partida.finalizar()

    assert partida.estado is EstadoPartida.NAO_INICIADA


def test_partida_perdida_conta_como_terminada():
    partida = criar_partida()
    partida.iniciar()

    for _ in range(3):
        partida.perder_tentativa()

    assert partida.terminou is True
