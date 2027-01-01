from unittest.mock import MagicMock

import pytest

from domain.combate.batalha import Batalha
from domain.nucleo.enums.batalha import ResultadoBatalha
from domain.nucleo.erros import CodeQuestErro, CombateEncerradoErro
from domain.personagens.personagem import Personagem


class PersonagemFake(Personagem):
    def atacar(self):
        pass

    def defender(self):
        pass

    def to_dict(self):
        campos = ("nome", "pontos_vida_max", "pontos_vida", "ataque", "defesa", "vivo")
        return {campo: getattr(self, campo) for campo in campos}

    @classmethod
    def from_dict(cls, dicionario):
        return cls(**dicionario)


@pytest.fixture
def jogador():
    mock = MagicMock()
    mock.to_dict.return_value = {"pontos_vida": 70}
    return mock


@pytest.fixture
def inimigo():
    mock = MagicMock()
    mock.to_dict.return_value = {"pontos_vida": 50}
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
    jogador.to_dict.assert_called_once_with()
    inimigo.to_dict.assert_called_once_with()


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


def test_reiniciar_com_personagens_de_verdade():
    heroi = PersonagemFake("Heroi", 100, 10, 5)
    slime = PersonagemFake("Slime", 50, 8, 2)
    batalha = Batalha(heroi, slime)
    batalha.iniciar()
    heroi.receber_dano(100)

    batalha.reiniciar()

    assert heroi.pontos_vida == 100
    assert heroi.vivo is True

def test_registrar_turno_alterna_a_vez(batalha, jogador, inimigo):
    batalha.iniciar()
    acao = MagicMock()

    primeiro = batalha.registrar_turno(acao, "acertou")
    segundo = batalha.registrar_turno(acao, "errou")

    assert primeiro.autor is jogador
    assert segundo.autor is inimigo
    assert batalha.turnos == (primeiro, segundo)
    assert batalha.vez is jogador


def test_registrar_turno_sem_iniciar(batalha):
    with pytest.raises(CodeQuestErro):
        batalha.registrar_turno(MagicMock(), "acertou")


def test_reiniciar_devolve_a_vez_ao_jogador(batalha, jogador):
    batalha.iniciar()
    batalha.registrar_turno(MagicMock(), "acertou")

    batalha.reiniciar()

    assert batalha.vez is jogador
    assert batalha.turnos == ()

@pytest.mark.parametrize(
    ("dano_heroi", "dano_slime", "esperado"),
    [
        (0, 0, ResultadoBatalha.EM_ANDAMENTO),
        (0, 50, ResultadoBatalha.VITORIA),
        (100, 0, ResultadoBatalha.DERROTA),
    ],
)
def test_resultado(dano_heroi, dano_slime, esperado):
    heroi = PersonagemFake("Heroi", 100, 10, 5)
    slime = PersonagemFake("Slime", 50, 8, 2)
    batalha = Batalha(heroi, slime)
    batalha.iniciar()

    heroi.receber_dano(dano_heroi)
    slime.receber_dano(dano_slime)

    assert batalha.resultado == esperado


def test_nao_registra_turno_apos_o_fim():
    heroi = PersonagemFake("Heroi", 100, 10, 5)
    slime = PersonagemFake("Slime", 50, 8, 2)
    batalha = Batalha(heroi, slime)
    batalha.iniciar()
    slime.receber_dano(50)

    with pytest.raises(CombateEncerradoErro):
        batalha.registrar_turno(MagicMock(), "acertou")
