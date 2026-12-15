from enum import StrEnum

class SlotsEquipaveis(StrEnum):
    """Regiões do corpo na qual um equipamento pode ser equipado"""
    
    CABECA = "cabeca"
    TRONCO = "tronco"
    MAO_ESQUERDA = "mao_esquerda"
    MAO_DIREITA = "mao_direita"
    PERNAS = "pernas"
    PES = "pes"