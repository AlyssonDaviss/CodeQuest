from enum import StrEnum


class ResultadoBatalha(StrEnum):
    """Situação de uma batalha, informada pela própria Batalha."""

    EM_ANDAMENTO = "em_andamento"
    VITORIA = "vitoria"
    DERROTA = "derrota"
