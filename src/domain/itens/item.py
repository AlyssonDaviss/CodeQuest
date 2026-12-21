from abc import ABC


class Item(ABC):
    """
    Item que é utilizável pelo Player
    """

    def __init__(self, nome: str, descricao: str):
        self.nome = nome
        self.descricao = descricao
        super().__init__()
