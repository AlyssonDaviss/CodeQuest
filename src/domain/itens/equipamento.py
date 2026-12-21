from src.domain.itens.item import Item
from src.domain.nucleo.erros import ErroItem
from src.domain.nucleo.enums.equipamento import SlotsEquipaveis
from src.domain.nucleo.mixins import EquipavelMixin


class Equipamento(EquipavelMixin, Item):
    """
    Item que não é consumível pelo usuário, mas pode ser utilizado batalhas por exemplo
    """

    def __init__(
        self,
        nome: str,
        descricao: str,
        bonus_ataque: int,
        bonus_defesa: int,
        tipo_bonus: str,
        slot: str
    ):
        super().__init__(nome=nome, descricao=descricao)
        self.bonus_ataque = bonus_ataque
        self.bonus_defesa = bonus_defesa
        self.tipo_bonus = tipo_bonus

        if slot in SlotsEquipaveis:
            self.slot = slot
        else:
            raise ErroItem("O slot equipável informado é inexistente")
