from enum import StrEnum


class EstadoPartida(StrEnum):
    """Situação em que a partida se encontra."""

    NAO_INICIADA = "nao_iniciada"
    EM_ANDAMENTO = "em_andamento"
    FINALIZADA = "finalizada"  # o jogador completou a trilha
    PERDIDA = "perdida"  # as tentativas acabaram
