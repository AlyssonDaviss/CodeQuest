import pytest

from domain.personagens.personagem import Personagem


class PersonagemFake(Personagem):
    def atacar(self):
        pass

    def defender(self):
        pass


@pytest.mark.parametrize(
    ("dano", "vida", "vivo"),
    [(30, 70, True), (100, 0, False), (150, 0, False)],
)
def test_receber_dano(dano, vida, vivo):
    personagem = PersonagemFake("Heroi", 100, 10, 5)
    personagem.receber_dano(dano)

    assert personagem.pontos_vida == vida
    assert personagem.vivo is vivo


@pytest.mark.parametrize(
    ("cura", "vida"),
    [(20, 70), (50, 100), (80, 100)],
)
def test_curar_vida(cura, vida):
    personagem = PersonagemFake("Heroi", 100, 10, 5)
    personagem.receber_dano(50)
    personagem.curar_vida(cura)

    assert personagem.pontos_vida == vida
