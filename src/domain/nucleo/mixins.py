from typing import Any

from domain.nucleo.erros import EmpilhavelErro


class EquipavelMixin:
    """Gerencia apenas os comportamentos de equipar e desequipar"""

    def __init__(self, **kwargs: Any) -> None:
        self.equipado = False
        super().__init__(**kwargs)

    def equipar(self):
        """Marca o item como equipado."""
        self.equipado = True

    def desequipar(self):
        """Marca o item como não equipado."""
        self.equipado = False


class EmpilhavelMixin:
    """Gerencia as configurações de pilha de um item específico no inventário"""

    def __init__(self, pilha_maxima: int, **kwargs: Any) -> None:
        if 2 < pilha_maxima < 64:
            self.pilha_maxima = pilha_maxima
        else:
            raise EmpilhavelErro("Pilha máxima fora do intervalo permitido")
        self.pilha_atual = 0
        super().__init__(**kwargs)

    def empilhar(self):
        """Adiciona uma unidade à pilha.

        Raises:
            EmpilhavelErro: se a pilha já atingiu o limite.
        """
        if self.pilha_atual < self.pilha_maxima:
            self.pilha_atual += 1
        else:
            raise EmpilhavelErro("Pilha máxima do item atingida")

    # TALVEZ NÃO SEJA PRECISO ESSE MÉTODO, BASTANDO APENAS SELECIONAR O ITEM PEGANDO UMA UNIDADE
    # def desempilhar(self):
    #     if self.pilha_atual >= 2:
    #         self.pilha_atual -= 1
    #     else:
    #         raise EmpilhavelErro("Pilha mínima do item atingida")

    def pilha_cheia(self):
        """Indica se a pilha atingiu a quantidade máxima."""
        return self.pilha_atual == self.pilha_maxima
