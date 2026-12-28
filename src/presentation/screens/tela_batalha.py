"""
Tela de batalha com informações sobre os dois oponentes. 
Também exibe botão para o inventário, botão para as ações do player e botão de abandonar batalha
"""

from typing import Any

import customtkinter as ctk


class TelaBatalha(ctk.CTkFrame):
    def __init__(self, master: Any, **kwargs):
        super().__init__(master, **kwargs)
