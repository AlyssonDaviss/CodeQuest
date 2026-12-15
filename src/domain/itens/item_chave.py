from src.domain.itens.item import Item


class ItemChave(Item):
    """
    Item usado para acessar novas regiões do jogo
    """

    def __init__(self, nome: str, descricao: str, empilhavel: bool, conceito_programacao: str):
        super().__init__(nome=nome, descricao=descricao, empilhavel=empilhavel)
        self.conceito_programacao = conceito_programacao
