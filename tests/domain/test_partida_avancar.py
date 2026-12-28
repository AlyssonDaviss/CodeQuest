from unittest.mock import MagicMock

import pytest

from domain.nucleo.enums.partida import EstadoPartida
from domain.nucleo.erros import CasaNaoConcluidaErro, PartidaNaoEmAndamentoErro
from domain.partida.partida import Partida


def criar_partida() -> Partida:
    return Partida(player=MagicMock(), trilha=MagicMock(), tentativas=3)


def test_avancar_move_para_a_proxima_casa():
    partida = criar_partida()
    partida.iniciar()
    partida.trilha.o_jogo_acabou.return_value = False

    resultado = partida.avancar()

    assert resultado is False
    partida.trilha.avancar.assert_called_once()


def test_avancar_no_fim_finaliza_a_partida():
    partida = criar_partida()
    partida.iniciar()
    partida.trilha.o_jogo_acabou.return_value = True

    resultado = partida.avancar()

    assert resultado is True
    assert partida.estado is EstadoPartida.FINALIZADA
    partida.trilha.avancar.assert_not_called()


def test_avancar_sem_iniciar_levanta_erro():
    partida = criar_partida()

    with pytest.raises(PartidaNaoEmAndamentoErro):
        partida.avancar()

    partida.trilha.avancar.assert_not_called()

def test_avancar_com_casa_nao_concluida_levanta_erro():
    partida = criar_partida()
    partida.iniciar()
    partida.trilha.o_jogo_acabou.return_value = False
    partida.trilha.casa_atual.return_value.concluida = False

    with pytest.raises(CasaNaoConcluidaErro):
        partida.avancar()

    partida.trilha.avancar.assert_not_called()
