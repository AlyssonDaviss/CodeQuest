"""
Tela com o enunciado e editor de código
"""

from typing import Any

import customtkinter as ctk


class TelaEditorCodigo(ctk.CTkFrame):
    def __init__(self, master: Any, **kwargs):
        super().__init__(master, **kwargs)
