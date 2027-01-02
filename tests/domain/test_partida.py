from unittest.mock import MagicMock

import pytest

from domain.nucleo.enums.partida import EstadoPartida, pode_transicionar
from domain.nucleo.enums.batalha import ResultadoBatalha
from domain.tabuleiro.casa_batalha import CasaBatalha
from domain.nucleo.erros import (
    CasaNaoConcluidaErro,
    ErroPartida,
    PartidaIncompletaErro,
    PartidaJaIniciadaErro,
    PartidaNaoEmAndamentoErro,
    CasaSemBatalhaErro,
)
from domain.partida.partida import Partida


def criar_partida() -> Partida:
    return Partida(player=MagicMock(), trilha=MagicMock(), tentativas=3)


def test_iniciar_muda_para_em_andamento():
    partida = criar_partida()
    partida.iniciar()

    assert partida.estado == EstadoPartida.EM_ANDAMENTO


def test_iniciar_duas_vezes_levanta_erro():
    partida = criar_partida()
    partida.iniciar()

    with pytest.raises(PartidaJaIniciadaErro):
        partida.iniciar()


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


def test_finalizar_com_jogo_acabado_muda_para_finalizada():
    partida = criar_partida()
    partida.iniciar()
    partida.trilha.o_jogo_acabou.return_value = True

    partida.finalizar()

    assert partida.estado is EstadoPartida.FINALIZADA
    assert partida.terminou is True


def test_finalizar_com_jogo_incompleto_levanta_erro():
    partida = criar_partida()
    partida.iniciar()
    partida.trilha.o_jogo_acabou.return_value = False

    with pytest.raises(PartidaIncompletaErro):
        partida.finalizar()

    assert partida.estado is EstadoPartida.EM_ANDAMENTO
    assert partida.terminou is False


def test_finalizar_sem_iniciar_levanta_erro():
    partida = criar_partida()

    with pytest.raises(PartidaNaoEmAndamentoErro):
        partida.finalizar()

    assert partida.estado is EstadoPartida.NAO_INICIADA


def test_partida_perdida_conta_como_terminada():
    partida = criar_partida()
    partida.iniciar()

    for _ in range(3):
        partida.perder_tentativa()

    assert partida.terminou is True


def test_perder_tentativa_diminui_uma():
    partida = criar_partida()
    partida.iniciar()

    partida.perder_tentativa()

    assert partida.tentativas == 2
    assert partida.estado is EstadoPartida.EM_ANDAMENTO


def test_perder_ultima_tentativa_muda_para_perdida():
    partida = criar_partida()
    partida.iniciar()

    for _ in range(3):
        partida.perder_tentativa()

    assert partida.tentativas == 0
    assert partida.estado is EstadoPartida.PERDIDA


def test_perder_tentativa_sem_iniciar_levanta_erro():
    partida = criar_partida()

    with pytest.raises(ErroPartida):
        partida.perder_tentativa()

    assert partida.tentativas == 3


def test_nao_iniciada_pode_ir_para_em_andamento():
    assert pode_transicionar(
        EstadoPartida.NAO_INICIADA,
        EstadoPartida.EM_ANDAMENTO,
    ) is True


def test_em_andamento_pode_ir_para_finalizada():
    assert pode_transicionar(
        EstadoPartida.EM_ANDAMENTO,
        EstadoPartida.FINALIZADA,
    ) is True


def test_em_andamento_pode_ir_para_perdida():
    assert pode_transicionar(
        EstadoPartida.EM_ANDAMENTO,
        EstadoPartida.PERDIDA,
    ) is True


def test_finalizada_nao_pode_ir_para_nao_iniciada():
    assert pode_transicionar(
        EstadoPartida.FINALIZADA,
        EstadoPartida.NAO_INICIADA,
    ) is False

def criar_partida_em_batalha(resultado: ResultadoBatalha) -> Partida:
    partida = criar_partida()
    casa = MagicMock(spec=CasaBatalha)
    casa.verificar_resultado.return_value = resultado
    partida.trilha.casa_atual.return_value = casa
    partida.iniciar()
    return partida


@pytest.mark.parametrize(
    "resultado, tentativas",
    [
        (ResultadoBatalha.EM_ANDAMENTO, 3),
        (ResultadoBatalha.VITORIA, 3),
        (ResultadoBatalha.DERROTA, 2),
    ],
)
def test_so_a_derrota_custa_tentativa(resultado, tentativas):
    partida = criar_partida_em_batalha(resultado)

    assert partida.verificar_batalha() == resultado
    assert partida.tentativas == tentativas


def test_derrota_na_ultima_tentativa_perde_a_partida():
    partida = criar_partida_em_batalha(ResultadoBatalha.DERROTA)

    for _ in range(3):
        partida.verificar_batalha()

    assert partida.estado is EstadoPartida.PERDIDA


def test_verificar_batalha_sem_iniciar_levanta_erro():
    partida = criar_partida()

    with pytest.raises(PartidaNaoEmAndamentoErro):
        partida.verificar_batalha()


def test_verificar_batalha_em_casa_sem_batalha_levanta_erro():
    partida = criar_partida()
    partida.iniciar()

    with pytest.raises(CasaSemBatalhaErro):
        partida.verificar_batalha()

    assert partida.tentativas == 3
