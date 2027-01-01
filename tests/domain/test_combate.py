from unittest.mock import MagicMock

import pytest

from domain.combate.batalha import Batalha
from domain.desafio.desafio import Desafio
from domain.nucleo.erros import CombateEncerradoErro
from domain.tabuleiro.casa_batalha import CasaBatalha
from domain.nucleo.enums.batalha import ResultadoBatalha


@pytest.fixture
def batalha() -> MagicMock:
    mock = MagicMock(spec=Batalha)
    mock.iniciar = MagicMock()  # nome provisório: troque pelo do COM-06
    return mock


@pytest.fixture
def casa(batalha: MagicMock) -> CasaBatalha:
    return CasaBatalha(
        numero=2,
        desafio=MagicMock(spec=Desafio),
        batalha=batalha,
    )


def test_aprovacao_inicia_a_batalha(casa, batalha):
    casa.registrar_resultado(aprovado=True)

    batalha.iniciar.assert_called_once()


def test_aprovacao_nao_conclui_a_casa(casa):
    casa.registrar_resultado(aprovado=True)

    assert casa.concluida is False


def test_aprovar_casa_ja_concluida_lanca_erro_e_nao_inicia_batalha(casa, batalha):
    casa._marcar_concluida()

    with pytest.raises(CombateEncerradoErro):
        casa.registrar_resultado(aprovado=True)

    batalha.iniciar.assert_not_called()

@pytest.mark.parametrize(
    ("resultado", "concluida", "reinicios"),
    [
        (ResultadoBatalha.EM_ANDAMENTO, False, 0),
        (ResultadoBatalha.VITORIA, True, 0),
        (ResultadoBatalha.DERROTA, False, 1),
    ],
)
def test_verificar_resultado(casa, batalha, resultado, concluida, reinicios):
    batalha.resultado = resultado

    assert casa.verificar_resultado() == resultado
    assert casa.concluida is concluida
    assert batalha.reiniciar.call_count == reinicios
