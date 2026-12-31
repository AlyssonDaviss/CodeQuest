from unittest.mock import MagicMock

import pytest

from domain.combate.acoes.acao import Acao
from domain.desafio.desafio import Desafio


class AcaoFake(Acao):
    def executar(self):
        return "executou"


def test_acao_e_abstrata():
    with pytest.raises(TypeError):
        Acao("Atacar", MagicMock(spec=Desafio))


def test_acao_guarda_os_dados():
    desafio = MagicMock(spec=Desafio)
    acao = AcaoFake("Atacar", desafio)

    assert acao.nome == "Atacar"
    assert acao.desafio is desafio
    assert acao.desbloqueada is False


def test_acao_pode_nascer_desbloqueada():
    acao = AcaoFake("Atacar", MagicMock(spec=Desafio), desbloqueada=True)

    assert acao.desbloqueada is True
