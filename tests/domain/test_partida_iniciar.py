from unittest.mock import MagicMock

import pytest

from domain.personagens.player import Player
from domain.nucleo.enums.partida import EstadoPartida
from domain.partida.partida import Partida
from domain.nucleo.erros import PartidaJaIniciadaErro


def criar_partida() -> Partida:
    # player e trilha falsos: o iniciar não depende deles
    return Partida(player=MagicMock(), trilha=MagicMock(), tentativas=3)


def test_iniciar_muda_para_em_andamento():
    partida = criar_partida()
    partida.iniciar()
    assert partida.estado == EstadoPartida.EM_ANDAMENTO
    # aja: ...
    # verifique: ...


def test_iniciar_duas_vezes_levanta_erro():
    partida = criar_partida()
    partida.iniciar()
    with pytest.raises(PartidaJaIniciadaErro):
        partida.iniciar()