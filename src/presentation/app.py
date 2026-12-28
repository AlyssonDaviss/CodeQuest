"""
Módulo que contém a janela principal do jogo, da qual deriva as demais telas
"""

import platform

import customtkinter as ctk

# from tkinter import PhotoImage  ICONE AINDA NÃO DEFINIDO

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
            """Faz a janela abrir por padrão em tela cheia e com o ícone personalizado"""
            if sistema == "Windows":
                self.state("zoomed")
                # self.iconbitmap("<icone.ico>")
            else:
                if sistema == "Linux":
                    self.attributes("-zoomed", True)
                else:  # macOS ("Darwin") e fallback seguro
                    largura = self.winfo_screenwidth()
                    altura = self.winfo_screenheight()
                    self.geometry(f"{largura}x{altura}+0+0")

                # Funciona para Linux e MacOS
                # icone = PhotoImage(file="<icone.png>")
                # self.iconphoto(True, icone)

        self.after(0, configurar_janela) # Previne falhas na inicialização ao garantir que o CustomTkinter já terminou suas configurações internas
