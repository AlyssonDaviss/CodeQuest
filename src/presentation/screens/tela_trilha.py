"""
Tela principal com as casas do tabuleiro
"""

from typing import Any

import customtkinter as ctk


class TelaTrilha(ctk.CTkFrame):
    def __init__(self, master: Any, **kwargs):
        super().__init__(master, **kwargs)
