from __future__ import annotations

from domain.combate.acoes.acao import Acao
from domain.itens.item import Item


class Recompensa:
    """Recompensa formada por experiência, item e ação opcional."""

    def __init__(self, xp: int, item: Item, acao_desbloqueada: Acao | None = None):
        self.xp = xp
        self.item = item
        self.acao_desbloqueada = acao_desbloqueada
