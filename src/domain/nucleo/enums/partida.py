from enum import StrEnum


class EstadoPartida(StrEnum):
    """Situação em que a partida se encontra."""

    NAO_INICIADA = "nao_iniciada"
    EM_ANDAMENTO = "em_andamento"
    FINALIZADA = "finalizada"  # o jogador completou a trilha
    PERDIDA = "perdida"  # as tentativas acabaram


TRANSICOES_VALIDAS: dict[EstadoPartida, frozenset[EstadoPartida]] = {
    EstadoPartida.NAO_INICIADA: frozenset({EstadoPartida.EM_ANDAMENTO}),
    EstadoPartida.EM_ANDAMENTO: frozenset({EstadoPartida.FINALIZADA, EstadoPartida.PERDIDA}),
    EstadoPartida.FINALIZADA: frozenset(),
    EstadoPartida.PERDIDA: frozenset(),
}


def pode_transicionar(atual: EstadoPartida, novo: EstadoPartida) -> bool:
    """Indica se a partida pode passar do estado atual para o novo."""
    return novo in TRANSICOES_VALIDAS[atual]
