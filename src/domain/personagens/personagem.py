from abc import ABC, abstractmethod
from typing import Any, Self

from domain.nucleo.erros import CodeQuestErro


class Personagem(ABC):
    """Classe abstrata para personagens:

    Attributes:
    _nome (str): Representa o nome do personagem
    _pontos_vida (int): Representa a quantidade de pontos de vida que o personagem possui
    _pontos_vida_max (int): Representa a quantidade máxima de pontos de vida de um personagem
    _ataque (int): Representa a quantidade de pontos de vida que o personagem retira do oponente ao atacar
    _defesa (int): Representa a quantidade de dano recebido que um personagem pode anular
    _vivo (bool): Indica se o personagem está vivo ou não
    """
    _nome: str
    _pontos_vida: int
    _pontos_vida_max: int
    _ataque: int
    _defesa: int
    _vivo: bool

    def __init__(
        self,
        nome: Any,
        pontos_vida_max: Any,
        ataque: Any,
        defesa: Any,
        pontos_vida = None,
        vivo = None
    ) -> None:

        self.nome = nome
        self.pontos_vida_max = pontos_vida_max

        if pontos_vida is None:
            self.pontos_vida = pontos_vida_max
        else:
            self.pontos_vida = pontos_vida

        self.ataque = ataque
        self.defesa = defesa

        if vivo is None:
            if pontos_vida == 0:
                self._vivo = False
            else:
                self._vivo = True
        else:
            self._vivo = vivo

    # Abaixo temos os getters e setters dos atributos de Personagem

    @property
    def nome(self) -> str:
        """Nome válido do personagem."""
        return self._nome

    @nome.setter
    def nome(self, nome) -> None:
        # Deve ser uma string
        if isinstance(nome, str):
            # Eliminando espaços inúteis
            nome = nome.strip()
            # Decidi por deixar o limite de caracteres em 100
            if 0 < len(nome) <= 100:
                self._nome = nome
            else:
                raise CodeQuestErro("O atributo 'nome' do personagem deve ter entre 0 e 100 caracteres")
        else:
            raise CodeQuestErro("O atributo 'nome' do personagem deve ser do tipo 'str'")

    @property
    def pontos_vida_max(self) -> int:
        """Quantidade máxima de pontos de vida."""
        return self._pontos_vida_max

    @pontos_vida_max.setter
    def pontos_vida_max(self, pontos_max) -> None:
        # bool é uma subclasse de int, por isso precisa ser excluído explicitamente.
        # Deve ser um inteiro
        if isinstance(pontos_max, int) and not isinstance(pontos_max, bool):
            # O personagem deve ter pelo menos 1 ponto de vida
            if pontos_max > 0:
                self._pontos_vida_max = pontos_max
            else:
                raise CodeQuestErro("O atributo 'pontos_vida_max' não pode ser menor ou igual a 0")
        else:
            raise CodeQuestErro("O atributo 'pontos_vida_max' do personagem deve ser do tipo 'int'")

    @property
    def pontos_vida(self) -> int:
        """Quantidade atual de pontos de vida."""
        return self._pontos_vida

    @pontos_vida.setter
    def pontos_vida(self, pontos_vida) -> None:
        # bool é uma subclasse de int, por isso precisa ser excluído explicitamente.
        if isinstance(pontos_vida, int) and not isinstance(pontos_vida, bool):
            # Não pode ser um valor maior que o que está em 'pontos_vida_max'
            if pontos_vida <= self.pontos_vida_max:
                # Não pode ser um valor negativo
                if pontos_vida >= 0:
                    self._pontos_vida = pontos_vida
                    if pontos_vida == 0:
                        self._vivo = False
                else:
                    raise CodeQuestErro("O atributo 'pontos_vida' do personagem não pode ser negativo")
            else:
                raise CodeQuestErro("O atributo 'pontos_vida' do personagem deve ser menor ou igual que 'pontos_vida_max'")
        else:
            raise CodeQuestErro("O atributo 'pontos_vida' deve ser do tipo 'int'")

    @property
    def ataque(self) -> int:
        """Valor usado como dano ou atributo de ataque."""
        return self._ataque

    @ataque.setter
    def ataque(self, ataque) -> None:
        # Deve ser um inteiro
        if isinstance(ataque, int) and not isinstance(ataque, bool):
            # Não pode ser valor negativo
            if ataque >= 0:
                self._ataque = ataque
            else:
                raise CodeQuestErro("O atributo 'ataque' do personagem não pode ser negativo")
        else:
            raise CodeQuestErro("O atributo 'ataque' do personagem deve ser do tipo 'int'")

    @property
    def defesa(self) -> int:
        """Valor usado como defesa do personagem."""
        return self._defesa

    @defesa.setter
    def defesa(self, defesa) -> None:
        # Deve ser um inteiro
        if isinstance(defesa, int) and not isinstance(defesa, bool):
            # Não pode ser valor negativo
            if defesa >= 0:
                self._defesa = defesa
            else:
                raise CodeQuestErro("O atributo 'defesa' do personagem não pode ser negativo")
        else:
            raise CodeQuestErro("O atributo 'defesa' do personagem deve ser do tipo 'int'")

    @property
    def vivo(self) -> bool:
        """Indica se o personagem possui pontos de vida."""
        return self._vivo

    # Abaixo temos os métodos de Personagem

    def receber_dano(self, dano: int) -> None:
        """
        Subtrai pontos de vida do personagem conforme o dano recebido
        """
        if dano >= self.pontos_vida:
            self.pontos_vida = 0
        else:
            self.pontos_vida -= dano

    def curar_vida(self, pontos_cura: int) -> None:
        """
        Recupera a vida do personagem conforme os pontos de cura recebidos
        """
        if self.pontos_vida + pontos_cura >= self.pontos_vida_max:
            self.pontos_vida = self.pontos_vida_max
        else:
            self.pontos_vida += pontos_cura

    def reviver(self, pontos_vida: int | None = None) -> None:
        """
        Revive o personagem, com uma quantidade determinada de pontos de vida (pontos_vida),
        por padrão é revivido com a capacidade máxima de pontos de vida
        """
        if pontos_vida == 0:
            raise CodeQuestErro("Um personagem não pode ser revivido com 0 pontos de vida")
        # Caso não seja passado o argumento 'pontos_vida'
        if pontos_vida is None:
            self.pontos_vida = self.pontos_vida_max
        # Se 'pontos_vida' for maior que 'pontos_vida_max', então o personagem ficará com a quantidade máxima
        elif pontos_vida > self.pontos_vida_max:
            self.pontos_vida = self.pontos_vida_max
        else:
            self.pontos_vida = pontos_vida
        self._vivo = True  # Revive o personagem

    def restaurar_estado(self, estado_salvo: dict[str, Any]) -> None:
        """
        Restaura o estado dos atributos do personagem a partir de um estado salvo
        """
        self.nome = estado_salvo["nome"]
        self.pontos_vida_max = estado_salvo["pontos_vida_max"]
        self.pontos_vida = estado_salvo["pontos_vida"]
        self.ataque = estado_salvo["ataque"]
        self.defesa = estado_salvo["defesa"]
        self._vivo = estado_salvo["vivo"]

    @abstractmethod
    def to_dict(self) -> dict[str, Any]:
        """
        Retorna o estado atual do personagem em um dicionário
        """
        pass

    @classmethod
    @abstractmethod
    def from_dict(cls, dicionario: dict[str, Any]) -> Self:
        """
        Instancia personagem através de um dicionário que contenha seus atributos
        """
        pass

    @abstractmethod
    def atacar(self):
        """Método abstrato que define o ataque do personagem."""
        pass

    @abstractmethod
    def defender(self):
        """Método abstrato que define a defesa do personagem."""
        pass
