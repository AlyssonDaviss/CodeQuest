from src.domain.itens.item import Item


class ItemChave(Item):
    """
    Item usado para acessar novas regiões do jogo
    """

    def __init__(self, nome: str, descricao: str, conceito_programacao: str):
        super().__init__(nome=nome, descricao=descricao)
        self.conceito_programacao = conceito_programacao
