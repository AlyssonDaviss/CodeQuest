import pytest

from domain.nucleo.erros import CodeQuestErro
from domain.personagens.personagem import Personagem

# Criando subclasse para testes

class PersonagemFake(Personagem):
    def atacar(self):
        pass

    def defender(self):
        pass

    def to_dict(self):
        pass

    def from_dict(self):
        pass

# Testando validacao de atributos

@pytest.mark.parametrize("nome", [
    (""),
    ("  "),
    ("aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"),
    (True),
    (123)
])
def test_nome_invalido(nome):
    with pytest.raises(CodeQuestErro):
        PersonagemFake(nome, 100, 5, 0)

@pytest.mark.parametrize("pontos_vida_max", [
    (0),
    (-1),
    (-100),
    (10.5),
    ("100"),
    (None),
    (True),
    (False),
])
def test_pontos_vida_max_invalido(pontos_vida_max):
    with pytest.raises(CodeQuestErro):
        PersonagemFake("Heroi", pontos_vida_max, 10, 5)


@pytest.mark.parametrize("pontos_vida", [
    (-1),
    (-50),
    (101),
    (10.5),
    ("50"),
    (True),
])
def test_pontos_vida_invalido(pontos_vida):
    with pytest.raises(CodeQuestErro):
        PersonagemFake("Heroi", 100, 10, 5, pontos_vida=pontos_vida)


def test_pontos_vida_zero_nasce_morto():
    personagem = PersonagemFake("Heroi", 100, 10, 5, pontos_vida=0)
    assert personagem.pontos_vida == 0
    assert personagem.vivo is False


@pytest.mark.parametrize("ataque", [
    (-1),
    (-20),
    (5.5),
    ("10"),
    (None),
    (True),
])
def test_ataque_invalido(ataque):
    with pytest.raises(CodeQuestErro):
        PersonagemFake("Heroi", 100, ataque, 5)


@pytest.mark.parametrize("defesa", [
    (-1),
    (-15),
    (3.2),
    ("5"),
    (None),
    (False),
])
def test_defesa_invalida(defesa):
    with pytest.raises(CodeQuestErro):
        PersonagemFake("Heroi", 100, 10, defesa)

# Testando metodos

@pytest.fixture
def personagem_fake():
    return PersonagemFake("Heroi", 100, 10, 5)

@pytest.mark.parametrize(
    ("dano", "vida", "vivo"),
    [(30, 70, True), (100, 0, False), (150, 0, False)],
)
def test_receber_dano(personagem_fake, dano, vida, vivo):
    personagem = personagem_fake
    personagem.receber_dano(dano)

    assert personagem.pontos_vida == vida
    assert personagem.vivo is vivo


def test_reviver_sem_vida(personagem_fake):
    personagem = personagem_fake
    personagem.pontos_vida -= personagem.pontos_vida_max
    with pytest.raises(CodeQuestErro, match= "não pode ser revivido com 0 pontos de vida"):
        personagem.reviver(0)


def test_reviver_vida_negativa(personagem_fake):
    personagem = personagem_fake
    personagem.pontos_vida -= personagem.pontos_vida_max
    with pytest.raises(CodeQuestErro, match= "'pontos_vida' do personagem não pode ser negativo"):
        personagem.reviver(-20)


@pytest.mark.parametrize("vida_esperada, argumento", [
    (100, 110),
    (1, 1),
    (100, 100),
    (58, 58),
    (100, 10000)
])
def test_reviver_diversos(personagem_fake, argumento, vida_esperada):
    personagem = personagem_fake
    personagem.pontos_vida -= personagem.pontos_vida_max
    personagem.reviver(argumento)

    assert personagem.pontos_vida == vida_esperada


@pytest.mark.parametrize(
    ("cura", "vida"),
    [(20, 70), (50, 100), (80, 100)],
)
def test_curar_vida(personagem_fake, cura, vida):
    personagem = personagem_fake
    personagem.receber_dano(50)
    personagem.curar_vida(cura)

    assert personagem.pontos_vida == vida

def test_criacao_valida_personagem():
    personagem = PersonagemFake("  Heroi  ", 100, 10, 5)

    assert personagem.nome == "Heroi"
    assert personagem.pontos_vida_max == 100
    assert personagem.pontos_vida == 100
    assert personagem.ataque == 10
    assert personagem.defesa == 5
    assert personagem.vivo is True

def test_restaurar_estado(personagem_fake):
    estado_salvo = {
        "nome": "Guerreiro Sombrio",
        "pontos_vida_max": 150,
        "pontos_vida": 40,
        "ataque": 25,
        "defesa": 12,
        "vivo": True,
    }

    personagem_fake.restaurar_estado(estado_salvo)

    assert personagem_fake.nome == "Guerreiro Sombrio"
    assert personagem_fake.pontos_vida_max == 150
    assert personagem_fake.pontos_vida == 40
    assert personagem_fake.ataque == 25
    assert personagem_fake.defesa == 12
    assert personagem_fake.vivo is True
