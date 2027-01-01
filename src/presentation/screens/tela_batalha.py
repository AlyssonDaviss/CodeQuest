"""
Tela de batalha com informações sobre os dois oponentes.
Também exibe botão para o inventário, botão para as ações do player e botão de abandonar batalha
"""

import customtkinter as ctk

from presentation.app import App
from presentation.navigation.gerenciador_telas import GerenciadorTelas
from presentation.screens.tela_base import TelaBase


class TelaBatalha(TelaBase):
    """Exibe a batalha e as ações disponíveis ao jogador."""

    def __init__(self, master: App, gerenciador: GerenciadorTelas):
        super().__init__(master, gerenciador)

    def criar_widgets(self):
        """Ainda não implementado."""
        pass
