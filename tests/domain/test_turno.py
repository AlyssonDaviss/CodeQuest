from unittest.mock import MagicMock

import pytest

from domain.combate.acoes.acao import Acao
from domain.combate.turno import Turno
from domain.personagens.personagem import Personagem


def criar_turno():
    autor = MagicMock(spec=Personagem)
    acao = MagicMock(spec=Acao)
    return Turno(autor, acao, "acertou"), autor, acao


def test_turno_guarda_os_dados():
    turno, autor, acao = criar_turno()

    assert turno.autor is autor
    assert turno.acao is acao
    assert turno.resultado == "acertou"


@pytest.mark.parametrize("campo", ["autor", "acao", "resultado"])
def test_turno_nao_pode_ser_alterado(campo):
    turno, _, _ = criar_turno()

    with pytest.raises(AttributeError):
        setattr(turno, campo, None)
