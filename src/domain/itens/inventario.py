from src.domain.itens.item import Item


class Inventario:
    def __init__(self, capacidade: int, itens: list[Item]):
        self.capacidade = capacidade
        self.itens = itens

    def adicionar(self):
        raise NotImplementedError

    def remover(self):
        raise NotImplementedError

    def esta_cheio(self):
        raise NotImplementedError

    def empilhar(self):
        raise NotImplementedError

    def descartar(self):
        raise NotImplementedError
