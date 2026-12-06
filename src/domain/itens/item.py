# from abc import ABC

"Implementar os como classe abstrata"


class Item:
    """
    Item que é utilizável pelo Player
    """

    def __init__(self, nome: str, descricao: str, empilhavel: bool):
        self.nome = nome
        self.descricao = descricao
        self.empilhavel = empilhavel
