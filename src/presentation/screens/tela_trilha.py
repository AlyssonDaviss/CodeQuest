"""
Tela principal com as casas do tabuleiro
"""

import customtkinter as ctk

from presentation.app import App
from presentation.navigation.gerenciador_telas import GerenciadorTelas
from presentation.screens.tela_base import TelaBase


class TelaTrilha(TelaBase):
    """
    É a tela com o trajeto, o tema e as casas de cada região.
    Possui 3 divisões principais: Cabeçalho, Área do Mapa e Painel Lateral
    """
    def __init__(self, master: App, gerenciador: GerenciadorTelas):
        super().__init__(master, gerenciador)

    def criar_widgets(self):
        """Cria o cabeçalho, a área do mapa e o painel lateral."""
        self.grid_columnconfigure(0, weight=3)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(1, weight=1)


        self._criar_cabecalho()
        self._criar_area_mapa()
        self._criar_painel_lateral()

    # ---------------- CABEÇALHO ----------------
    def _criar_cabecalho(self):
        """Cria o cabeçalho com título, subtítulo e botão de perfil."""
        self.cabecalho = ctk.CTkFrame(
            self,
            fg_color="#243B30",
            height=80
        )
        self.cabecalho.grid(
            row=0,
            column=0,
            columnspan=2,
            sticky="ew"
        )
        self.cabecalho.grid_propagate(False)
        self.cabecalho.grid_columnconfigure(1, weight=1)

        self.titulo = ctk.CTkLabel(
            self.cabecalho,
            text="CodeQuest",
            font=ctk.CTkFont(size=30, weight="bold"),
            text_color="#F4EBD0"
        )
        self.titulo.grid(row=0, column=0, padx=30, pady=20)

        self.subtitulo = ctk.CTkLabel(
            self.cabecalho,
            text="Sua Jornada Pelo Mundo Python!",
            font=ctk.CTkFont(size=15, weight="bold"),
            text_color="#A9C5A8"
        )
        self.subtitulo.grid(row=0, column=1, sticky="w", padx=20)

        self.botao_perfil = ctk.CTkButton(
            self.cabecalho,
            text="PERFIL",
            width=100,
            height=40,
            fg_color="#365342",
            hover_color="#496A53",
            text_color="#F4EBD0"
        )
        self.botao_perfil.grid(row=0, column=2, padx=30)

    # ---------------- ÁREA DO MAPA ----------------
    def _criar_area_mapa(self):
        """Cria a área visual da região e seu mapa."""
        self.area_mapa = ctk.CTkFrame(
            self,
            fg_color="#31583D",
            corner_radius=10
        )
        self.area_mapa.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=(25, 10),
            pady=20
        )
        self.area_mapa.grid_rowconfigure(2, weight=1)
        self.area_mapa.grid_columnconfigure(0, weight=1)

        self.titulo_regiao = ctk.CTkLabel(
            self.area_mapa,
            text="🌲FLORESTA",
            font=ctk.CTkFont(size=25, weight="bold"),
            text_color="#F4EBD0"
        )
        self.titulo_regiao.grid(row=0, column=0, pady=(25, 5))

        self.subtitulo_regiao = ctk.CTkLabel(
            self.area_mapa,
            text="REGIÃO I • Variáveis e Tipos",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="#B9D1B4"
        )
        self.subtitulo_regiao.grid(row=1, column=0, pady=(0, 15))

        # Espaço reservado para a imagem de fundo.
        self.area_imagem = ctk.CTkFrame(
            self.area_mapa,
            fg_color="transparent"
        )
        self.area_imagem.grid(
            row=2,
            column=0,
            sticky="nsew",
            padx=15,
            pady=(0, 15)
        )

    # ---------------- PAINEL LATERAL ----------------
    def _criar_painel_lateral(self):
        """Cria o painel lateral com status e informações da jornada."""
        self.painel_lateral = ctk.CTkFrame(
            self,
            fg_color="#243B30",
            corner_radius=10,
            width=270
        )
        self.painel_lateral.grid(
            row=1,
            column=1,
            sticky="nsew",
            padx=(10, 25),
            pady=20
        )
        self.painel_lateral.grid_propagate(False)

        self.titulo_painel = ctk.CTkLabel(
            self.painel_lateral,
            text="SUA JORNADA",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color="#F4EBD0"
        )
        self.titulo_painel.pack(pady=(20, 15))

        # ---------------- STATUS DO JOGADOR ----------------
        self.label_vidas = ctk.CTkLabel(
            self.painel_lateral,
            text="VIDAS",
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color="#A9C5A8"
        )
        self.label_vidas.pack(pady=(5, 3))

        self.valor_vidas = ctk.CTkLabel(
            self.painel_lateral,
            text="❤️  ❤️  ❤️",
            font=ctk.CTkFont(size=19)
        )
        self.valor_vidas.pack(pady=(0, 10))

        self.status_recursos = ctk.CTkFrame(
            self.painel_lateral,
            fg_color="transparent"
        )
        self.status_recursos.pack(fill="x", padx=15, pady=5)

        self.moedas = ctk.CTkLabel(
            self.status_recursos,
            text="🪙  0",
            font=ctk.CTkFont(size=15, weight="bold"),
            text_color="#E7D69F"
        )
        self.moedas.pack(side="left", expand=True)

        self.xp = ctk.CTkLabel(
            self.status_recursos,
            text="⭐  0 XP",
            font=ctk.CTkFont(size=15, weight="bold"),
            text_color="#A9C5A8"
        )
        self.xp.pack(side="left", expand=True)

        # ---------------- INFORMAÇÕES DA REGIÃO ----------------
        self.separador = ctk.CTkFrame(
            self.painel_lateral,
            height=2,
            fg_color="#496A53"
        )
        self.separador.pack(fill="x", padx=20, pady=15)

        self.nome_regiao = ctk.CTkLabel(
            self.painel_lateral,
            text="FLORESTA",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color="#E7D69F"
        )
        self.nome_regiao.pack(pady=(5, 3))

        self.descricao_regiao = ctk.CTkLabel(
            self.painel_lateral,
            text="Lorem ipsum dolor",
            font=ctk.CTkFont(size=13),
            text_color="#D1E0C9",
            wraplength=220
        )
        self.descricao_regiao.pack(pady=(0, 15))

        # ---------------- CONCEITOS ----------------
        self.titulo_conceitos = ctk.CTkLabel(
            self.painel_lateral,
            text="CONCEITOS ABORDADOS",
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color="#A9C5A8"
        )
        self.titulo_conceitos.pack(pady=(5, 10))

        self.conceitos = ctk.CTkFrame(
            self.painel_lateral,
            fg_color="#365342",
            corner_radius=10
        )
        self.conceitos.pack(fill="x", padx=18, pady=5)

        conceitos = [
            "Variáveis",
            "Tipos de dados",
            "Entrada e saída"
        ]

        for conceito in conceitos:
            ctk.CTkLabel(
                self.conceitos,
                text=f"•  {conceito}",
                font=ctk.CTkFont(size=13),
                text_color="#E0E9D9",
                anchor="w"
            ).pack(fill="x", padx=15, pady=7)

        # ---------------- BOTÕES ----------------
        self.botao_proxima_regiao = ctk.CTkButton(
            self.painel_lateral,
            text="PRÓXIMA REGIÃO",
            height=45,
            fg_color="#B68B4C",
            hover_color="#C99D5E",
            text_color="#243B30"
        )
        self.botao_proxima_regiao.pack(
            side="bottom",
            fill="x",
            padx=18,
            pady=(5, 15)
        )

        self.botao_regiao_anterior = ctk.CTkButton(
            self.painel_lateral,
            text="REGIÃO ANTERIOR",
            height=38,
            fg_color="transparent",
            border_width=1,
            border_color="#78947A",
            hover_color="#365342",
            text_color="#D1E0C9"
        )
        self.botao_regiao_anterior.pack(
            side="bottom",
            fill="x",
            padx=18,
            pady=5
        )

        self.botao_voltar = ctk.CTkButton(
            self.painel_lateral,
            text="VOLTAR AO MENU",
            height=38,
            fg_color="transparent",
            border_width=1,
            border_color="#78947A",
            hover_color="#365342",
            text_color="#D1E0C9"
        )
        self.botao_voltar.pack(
            side="bottom",
            fill="x",
            padx=18,
            pady=5
        )
