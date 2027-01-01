from ..nucleo.enums.batalha import ResultadoBatalha
from ..nucleo.erros import CodeQuestErro, CombateEncerradoErro
from ..personagens.personagem import Personagem
from .acoes.acao import Acao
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
        self._vez = jogador

    @property
    def jogador(self) -> Personagem:
        """Personagem que representa o jogador."""
        return self._jogador

    @property
    def inimigo(self) -> Personagem:
        """Personagem que representa o inimigo."""
        return self._inimigo

    @property
    def turnos(self) -> tuple[Turno, ...]:
        """Turnos registrados na batalha."""
        return tuple(self._turnos)

    @property
    def iniciada(self) -> bool:
        """Indica se o estado inicial da batalha foi salvo."""
        return self._iniciada

    @property
    def vez(self) -> Personagem:
        """Personagem que pode realizar o próximo turno."""
        return self._vez

    @property
    def resultado(self) -> ResultadoBatalha:
        """Situação atual da batalha."""
        if self.jogador.vivo and self.inimigo.vivo:
            return ResultadoBatalha.EM_ANDAMENTO
        if self.jogador.vivo:
            return ResultadoBatalha.VITORIA
        return ResultadoBatalha.DERROTA

    def iniciar(self) -> None:
        """Salva o estado dos personagens e começa a batalha."""
        self._estado_jogador = self._jogador.to_dict()
        self._estado_inimigo = self._inimigo.to_dict()
        self._iniciada = True

    def reiniciar(self) -> None:
        """Volta ao estado do início da batalha."""
        # Sem iniciar, não existe estado salvo para restaurar.
        if not self._iniciada:
            return
        self._jogador.restaurar_estado(self._estado_jogador)
        self._inimigo.restaurar_estado(self._estado_inimigo)
        self._turnos.clear()
        # Reiniciar devolve a iniciativa ao jogador.
        self._vez = self._jogador

    def registrar_turno(self, acao: Acao, resultado: str) -> Turno:
        """Registra um turno e alterna a vez dos personagens.

        Raises:
            CodeQuestErro: se a batalha não foi iniciada.
            CombateEncerradoErro: se a batalha já terminou.
        """
        if not self._iniciada:
            raise CodeQuestErro("A batalha não foi iniciada")
        if self.resultado != ResultadoBatalha.EM_ANDAMENTO:
            raise CombateEncerradoErro("A batalha já terminou")
        turno = Turno(self._vez, acao, resultado)
        self._turnos.append(turno)
        # Só alterna a vez depois de registrar a jogada atual.
        if self._vez is self.jogador:
            self._vez = self.inimigo
        else:
            self._vez = self.jogador
        return turno
