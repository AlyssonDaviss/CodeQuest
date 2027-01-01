from domain.itens.item import Item


class Inventario:
    """Armazena itens respeitando uma capacidade definida."""

    def __init__(self, capacidade: int, itens: list[Item]):
        self.capacidade = capacidade
        self.itens = itens

    def adicionar(self):
        """Não implementado."""
        raise NotImplementedError

    def remover(self):
        """Não implementado."""
        raise NotImplementedError

    def esta_cheio(self):
        """Não implementado."""
        raise NotImplementedError

    def descartar(self):
        """Não implementado."""
        raise NotImplementedError
