"""
Módulo que contém a janela principal do jogo, da qual deriva as demais telas
"""

from typing import Tuple
import platform
import customtkinter as ctk
# from tkinter import PhotoImage  ICONE AINDA NÃO DEFINIDO

sistema = platform.system()
ctk.set_appearance_mode("dark")

class App(ctk.CTk):
    def __init__(self, fg_color: str | Tuple[str, str] | None = None, **kwargs):
        super().__init__(fg_color, **kwargs)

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

        

janela = App()
janela.mainloop()
