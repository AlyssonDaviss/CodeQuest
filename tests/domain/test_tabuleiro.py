from unittest.mock import MagicMock

import pytest

from domain.desafio.desafio import Desafio
from domain.tabuleiro.casa import Casa
from domain.tabuleiro.casa_comum import CasaComum
from domain.tabuleiro.regiao import Regiao


def test_casa_e_abstrata():
    with pytest.raises(TypeError):
        Casa(1, None)


@pytest.fixture
def desafio_stub() -> MagicMock:
    return MagicMock(spec=Desafio)


def test_nasce_nao_concluida(desafio_stub: MagicMock) -> None:
    casa = CasaComum(1, desafio_stub)
    assert casa.numero == 1
    assert casa._concluida is False


def test_aprovado_conclui(desafio_stub: MagicMock) -> None:
    casa = CasaComum(1, desafio_stub)
    casa.registrar_resultado(aprovado=True)
    assert casa.concluida is True


def test_reprovado_nao_conclui(desafio_stub: MagicMock) -> None:
    casa = CasaComum(1, desafio_stub)
    casa.registrar_resultado(aprovado=False)
    assert casa.concluida is False


def test_reiniciar(desafio_stub: MagicMock) -> None:
    casa = CasaComum(1, desafio_stub)
    casa.registrar_resultado(aprovado=True)
    casa.reiniciar()
    assert casa.concluida is False


def criar_regiao(*concluidas: bool) -> Regiao:
    regiao = Regiao.__new__(Regiao)
    regiao._casas = [MagicMock(concluida=valor) for valor in concluidas]
    return regiao


def test_regiao_com_todas_as_casas_concluidas():
    regiao = criar_regiao(True, True, True)

    assert regiao.esta_concluida() is True


def test_regiao_com_a_ultima_casa_pendente():
    regiao = criar_regiao(True, True, False)

    assert regiao.esta_concluida() is False


def test_regiao_com_nenhuma_casa_concluida():
    regiao = criar_regiao(False, False)

    assert regiao.esta_concluida() is False
