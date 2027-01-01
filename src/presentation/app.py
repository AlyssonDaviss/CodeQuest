"""
Módulo que contém a janela principal do jogo, da qual deriva as demais telas
"""

import platform

import customtkinter as ctk

sistema = platform.system()
ctk.set_appearance_mode("dark")

class App(ctk.CTk):
    """
    Janela única do sistema com título, dimensões e afins. As telas específicas estão vinculadas a ela
    """
    def __init__(self):
        super().__init__()

        self.title("CodeQuest")

        def configurar_janela():
            """Faz a janela abrir em tela cheia de acordo com o sistema."""
            if sistema == "Windows":
                self.state("zoomed")
            else:
                if sistema == "Linux":
                    self.attributes("-zoomed", True)
                else:
                    # macOS usa o tamanho da tela porque não aceita o estado zoomed do Windows.
                    largura = self.winfo_screenwidth()
                    altura = self.winfo_screenheight()
                    self.geometry(f"{largura}x{altura}+0+0")

        # Aguarda o CustomTkinter terminar a inicialização antes de configurar a janela.
        self.after(0, configurar_janela)
