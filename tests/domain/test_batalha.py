from unittest.mock import MagicMock

import pytest

from domain.combate.batalha import Batalha


@pytest.fixture
def jogador():
    mock = MagicMock()
    mock.salvar_estado.return_value = {"pontos_vida": 70}
    return mock


@pytest.fixture
def inimigo():
    mock = MagicMock()
    mock.salvar_estado.return_value = {"pontos_vida": 50}
    return mock


@pytest.fixture
def batalha(jogador, inimigo):
    return Batalha(jogador, inimigo)


def test_batalha_nasce_parada(batalha):
    assert batalha.iniciada is False
    assert batalha.turnos == ()


def test_iniciar_salva_o_estado_dos_dois(batalha, jogador, inimigo):
    batalha.iniciar()

    assert batalha.iniciada is True
    jogador.salvar_estado.assert_called_once_with()
    inimigo.salvar_estado.assert_called_once_with()


def test_reiniciar_restaura_os_dois(batalha, jogador, inimigo):
    batalha.iniciar()

    batalha.reiniciar()

    jogador.restaurar_estado.assert_called_once_with({"pontos_vida": 70})
    inimigo.restaurar_estado.assert_called_once_with({"pontos_vida": 50})
    assert batalha.iniciada is True
    assert batalha.turnos == ()


def test_reiniciar_batalha_parada_nao_faz_nada(batalha, jogador, inimigo):
    batalha.reiniciar()

    assert batalha.iniciada is False
    jogador.restaurar_estado.assert_not_called()
    inimigo.restaurar_estado.assert_not_called()