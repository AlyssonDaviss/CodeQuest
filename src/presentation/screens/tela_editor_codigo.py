"""
Tela com o enunciado e editor de código
"""

import customtkinter as ctk

from presentation.app import App
from presentation.navigation.gerenciador_telas import GerenciadorTelas
from presentation.screens.tela_base import TelaBase


class TelaEditorCodigo(TelaBase):
    """Exibe o enunciado e o editor de código do desafio."""

    def __init__(self, master: App, gerenciador: GerenciadorTelas):
            super().__init__(master, gerenciador)

    def criar_widgets(self):
        """Ainda não implementado."""
        pass

