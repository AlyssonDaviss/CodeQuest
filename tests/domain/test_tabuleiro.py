from unittest.mock import MagicMock

import pytest

from domain.desafio.desafio import Desafio
from domain.tabuleiro.casa_comum import CasaComum
from domain.tabuleiro.casa import Casa

# Casas

# Casa comum

def test_casa_e_abstrata():
    with pytest.raises(TypeError):
        Casa(1, None)

@pytest.fixture
def desafio_stub() -> MagicMock:
    return MagicMock(spec=Desafio)

def test_nasce_nao_concluida(desafio_stub : MagicMock) -> None:
    casa = CasaComum(1, desafio_stub)
    assert casa.numero == 1
    assert casa._concluida is False


def test_aprovado_conclui(desafio_stub : MagicMock) -> None:
    casa = CasaComum(1, desafio_stub)
    casa.concluir = True
    assert casa._concluida is True


def test_reprovado_nao_conclui(desafio_stub : MagicMock) -> None:
    casa = CasaComum(1, desafio_stub)
    casa.concluir = False
    assert casa._concluida is False


def test_reiniciar(desafio_stub : MagicMock) -> None:
    casa = CasaComum(1, desafio_stub)
    casa.concluir = False
    casa.reiniciar()
    assert casa._concluida is False
