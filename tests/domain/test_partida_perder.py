from unittest.mock import MagicMock

import pytest

from domain.nucleo.enums.partida import EstadoPartida
from domain.nucleo.erros import ErroPartida
from domain.partida.partida import Partida


def criar_partida() -> Partida:
    return Partida(player=MagicMock(), trilha=MagicMock(), tentativas=3)


def test_perder_tentativa_diminui_uma():
    partida = criar_partida()
    partida.iniciar()

    partida.perder_tentativa()

    assert partida.tentativas == 2
    assert partida.estado is EstadoPartida.EM_ANDAMENTO


def test_perder_ultima_tentativa_muda_para_perdida():
    partida = criar_partida()
    partida.iniciar()

    for _ in range(3):
        partida.perder_tentativa()

    assert partida.tentativas == 0
    assert partida.estado is EstadoPartida.PERDIDA


def test_perder_tentativa_sem_iniciar_levanta_erro():
    partida = criar_partida()

    with pytest.raises(ErroPartida):
        partida.perder_tentativa()

    assert partida.tentativas == 3
