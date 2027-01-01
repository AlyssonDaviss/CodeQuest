from ..nucleo.erros import CodeQuestErro, CombateEncerradoErro
from ..personagens.personagem import Personagem
from .acoes.acao import Acao
from .turno import Turno
from ..nucleo.enums.batalha import ResultadoBatalha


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

    @property
    def vez(self) -> Personagem:
        return self._vez

    @property
    def resultado(self) -> ResultadoBatalha:
        if self.jogador.vivo and self.inimigo.vivo:
            return ResultadoBatalha.EM_ANDAMENTO
        if self.jogador.vivo:
            return ResultadoBatalha.VITORIA
        return ResultadoBatalha.DERROTA
        
    def iniciar(self) -> None:
        """Salva o estado dos personagens e começa a batalha."""
        # Guardar o estado do jogador e do inimigo
        self._estado_jogador = self._jogador.to_dict()
        self._estado_inimigo = self._inimigo.to_dict()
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
        # Devolve a vez ao jogador
        self._vez = self._jogador

    def registrar_turno(self, acao: Acao, resultado: str) -> Turno:
        # Verifica se a batalha está iniciada
        if not self._iniciada:
            raise CodeQuestErro("A batalha não foi iniciada")
        if self.resultado != ResultadoBatalha.EM_ANDAMENTO:
            raise CombateEncerradoErro("A batalha já terminou")
        # Cria o turno e adiciona na lista
        turno = Turno(self._vez, acao, resultado)
        self._turnos.append(turno)
        # Alterna o turno
        if self._vez is self.jogador:
            self._vez = self.inimigo
        else:
            self._vez = self.jogador
        # Devolve o turno
        return turno
