from unittest.mock import MagicMock

import pytest

from domain.nucleo.enums.partida import EstadoPartida, pode_transicionar


def test_nao_iniciada_pode_ir_para_em_andamento():
    assert pode_transicionar(EstadoPartida.NAO_INICIADA, EstadoPartida.EM_ANDAMENTO) is True


def test_em_andamento_pode_ir_para_finalizada():
    assert pode_transicionar(EstadoPartida.EM_ANDAMENTO, EstadoPartida.FINALIZADA) is True


def test_em_andamento_pode_ir_para_perdida():
    assert pode_transicionar(EstadoPartida.EM_ANDAMENTO, EstadoPartida.PERDIDA) is True

def test_finalizada_nao_pode_ir_para_nao_iniciada():
    assert pode_transicionar(EstadoPartida.FINALIZADA, EstadoPartida.NAO_INICIADA) is False