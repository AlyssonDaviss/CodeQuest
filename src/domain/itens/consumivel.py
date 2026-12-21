from src.domain.itens.item import Item
from src.domain.nucleo.mixins import EmpilhavelMixin


class Consumivel(EmpilhavelMixin, Item):
    """
    Item que pode ser consumido pelo Player
    """

    def __init__(
        self, 
        nome: str, 
        descricao: str, 
        pilha_maxima: int,
        efeito: int, 
        quantidade: int
    ):
        super().__init__(
            nome=nome,
            descricao=descricao,
            pilha_maxima=pilha_maxima,
        )
        self.efeito = efeito
        self.quantidade = quantidade

    def usar(self):
        raise NotImplementedError

    def esta_esgotado(self):
        raise NotImplementedError
