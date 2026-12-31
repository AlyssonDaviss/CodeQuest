from ..personagens.personagem import Personagem
from .turno import Turno


class Batalha:
    """Coordena a luta entre o jogador e o inimigo."""

    def __init__(self, jogador: Personagem, inimigo: Personagem) -> None:
        self._jogador = jogador
        self._inimigo = inimigo
        self._turnos: list[Turno] = []
        self._iniciada = False
        self._estado_jogador: dict[str, int] = {}
        self._estado_inimigo: dict[str, int] = {}

    @property
    def jogador(self) -> Personagem:
        return self._jogador

    @property
    def inimigo(self) -> Personagem:
        return self._inimigo

    @property
    def turnos(self) -> tuple[Turno, ...]:
        return tuple(self._turnos)

    @property
    def iniciada(self) -> bool:
        return self._iniciada

    def iniciar(self) -> None:
        """Salva o estado dos personagens e começa a batalha."""
        # Guardar o estado do jogador e do inimigo
        self._estado_jogador = self._jogador.salvar_estado()
        self._estado_inimigo = self._inimigo.salvar_estado()
        # Marcar como iniciada
        self._iniciada = True

    def reiniciar(self) -> None:
        """Volta ao estado do início da batalha."""
        # Se não foi iniciada, sair
        if not self._iniciada:
            return
        # Restaurar o jogador e o inimigo
        # objeto.metodo(dado)
        self._jogador.restaurar_estado(self._estado_jogador)
        # objeto.metodo(dado)
        self._inimigo.restaurar_estado(self._estado_inimigo)
        # Limpar os turnos
        self._turnos.clear()