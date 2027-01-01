class Desafio:
    """Dados usados para apresentar e testar um desafio."""

    def __init__(self, enunciado: str, codigo_inicial: str, testes: list[str]):
        self.enunciado = enunciado
        self.codigo_inicial = codigo_inicial
        self.testes = testes
