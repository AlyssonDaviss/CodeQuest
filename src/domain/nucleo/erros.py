from __future__ import annotations


class CodeQuestErro(Exception):
    """Erro base de todo o jogo.

    Capturar ``CodeQuestErro`` pega qualquer erro previsto pelo domínio,
    sem esconder erros inesperados (``TypeError``, ``KeyError`` etc.).
    """

    mensagem_padrao = "Ocorreu um erro no CodeQuest."

    def __init__(self, mensagem: str | None = None) -> None:
        self._mensagem = mensagem or self.mensagem_padrao
        super().__init__(self._mensagem)

    @property
    def mensagem(self) -> str:
        """Texto pronto para ser exibido ao jogador."""
        return self._mensagem


# Tabuleiro

class ErroTabuleiro(CodeQuestErro):
    """Erro ao navegar ou montar o tabuleiro."""

    mensagem_padrao = "Erro no tabuleiro."


class FimDaTrilhaErro(ErroTabuleiro):
    """Tentativa de avançar quando não existe próxima casa."""

    mensagem_padrao = "Não há próxima casa: você chegou ao fim da trilha."


# Partida

class ErroPartida(CodeQuestErro):
    """Erro no estado ou nas regras gerais da partida."""

    mensagem_padrao = "Erro na partida."

class PartidaJaIniciadaErro(ErroPartida):
    """A partida já foi iniciada e não pode ser iniciada novamente."""

    mensagem_padrao = "A partida já foi iniciada."

class PartidaNaoEmAndamentoErro(ErroPartida):
    """Ação pedida quando a partida não está em andamento."""

    mensagem_padrao = "A partida não está em andamento."

class PartidaEncerradaErro(ErroPartida):
    """Ação pedida depois que a partida já terminou."""

    mensagem_padrao = "A partida já foi encerrada."

class CasaNaoConcluidaErro(CodeQuestErro):
    """Erro ao tentar avançar sem concluir a casa atual."""

    mensagem_padrao = "A casa atual não foi concluída."

class PartidaIncompletaErro(CodeQuestErro):
    """Erro ao tentar finalizar a partida com casas ainda pendentes."""

    mensagem_padrao = "Ainda existem casas a serem concluídas na partida."

class CasaSemBatalhaErro(CodeQuestErro):
    """Ação pedida quando a casa não tem batalha."""

    mensagem_padrao = "Esta casa não tem batalha."


# Sandbox

class ErroSandbox(CodeQuestErro):
    """Classe base de todos os erros na sandbox"""

    pass


class FuncaoProibidaErro(ErroSandbox):
    """Erro lançado ao usar uma função ou recurso bloqueado."""

    def __ini__(self, nome: str, motivo: str):
        self.nome = nome
        self.motivo = motivo
        super().__init__(f"'{nome}' não pode ser usado: {motivo}.")


# Combate

class ErroCombate(CodeQuestErro):
    """Erro durante uma batalha."""

    mensagem_padrao = "Erro no combate."

class CombateEncerradoErro(ErroCombate):
    """Ação pedida em uma batalha que já acabou."""

    mensagem_padrao = "O combate já terminou."


# Inventario

class ErroInventario(CodeQuestErro):
    """Erro ao manipular o inventário."""

    mensagem_padrao = "Erro no inventário."


class EmpilhavelErro(ErroInventario):
    "Erro ao tentar empilhar um item no inventário"

    mensagem_padrao = "Erro ao manipular pilha do item no inventário"


# Itens

class ErroItem(CodeQuestErro):
    """Erro ao lidar com um tipo de item"""

    mensagem_padrao = "Erro ao manipular item."
