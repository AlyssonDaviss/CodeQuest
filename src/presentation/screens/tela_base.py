"""Classe abstrata que servirá como modelo para as telas concretas"""


from abc import ABC, abstractmethod

import customtkinter as ctk

from presentation.app import App
from presentation.navigation.gerenciador_telas import GerenciadorTelas


class TelaBase(ABC, ctk.CTkFrame):
    """
    Classe abstrata que é o modelo para todas as telas que ocupam a janela inteira    
    """
    def __init__(self, master: App, gerenciador: GerenciadorTelas):
        """
        Args:
            master (App): é o widget pai ao qual a tela se vinculará
            gerenciador (GerenciadorTelas): quem define a comunicação com o sistema de navegação
        """
        super().__init__(master=master)
        self.gerenciador = gerenciador
        self.pack(fill="both", expand=True)  # Faz ocupar a janela inteira

        self.criar_widgets()  # Cria os widgets automaticamente

    @abstractmethod
    def criar_widgets(self):
        pass
