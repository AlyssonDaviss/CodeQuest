from unittest.mock import MagicMock

from domain.tabuleiro.regiao import Regiao


def criar_regiao(*concluidas: bool) -> Regiao:
    regiao = Regiao.__new__(Regiao)  # cria sem chamar o __init__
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