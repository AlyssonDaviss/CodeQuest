from abc import ABC, abstractmethod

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

    def __init__(
        self,
        nome: str,
        pontos_vida_max: int,
        ataque: int,
        defesa: int,
        vivo: bool = True
    ) -> None:
        self._nome = nome
        self._pontos_vida_max = pontos_vida_max
        self._pontos_vida = pontos_vida_max
        self._ataque = ataque
        self._defesa = defesa
        self._vivo = vivo

    # Abaixo temos os getters e setters dos atríbutos de Personagem ( achei melhor todos ter )

    @property
    def nome(self) -> str:
        return self._nome

    @nome.setter
    def nome(self, nome) -> None:
        nome = nome.strip() # Eliminando espaços inúteis
        if isinstance(nome, str): # Deve ser uma string
            if len(nome) <= 100: # Decidi por deixar o limite de caracteres em 100
                self._nome = nome
            else:
                raise CodeQuestErro("O atributo 'nome' do personagem deve ter no máximo 100 caracteres")
        else:
            raise CodeQuestErro("O atributo 'nome' do personagem deve ser do tipo 'str'")

    @property
    def pontos_vida_max(self) -> int:
        return self._pontos_vida_max

    @pontos_vida_max.setter
    def pontos_vida_max(self, pontos_max) -> None:
        if isinstance(pontos_max, int): # Deve ser um inteiro
            if pontos_max > 0: # O personagem deve ter pelo menos 1 ponto de vida
                self._pontos_vida_max = pontos_max
            else:
                raise CodeQuestErro("O atributo 'pontos_vida_max' não pode ser menor ou igual a 0")
        else:
            raise CodeQuestErro("O atributo 'pontos_vida_max' do personagem deve ser do tipo 'int'")

    @property
    def pontos_vida(self) -> int:
        return self._pontos_vida

    @pontos_vida.setter
    def pontos_vida(self, pontos_vida) -> None:
        if isinstance(pontos_vida, int): # Deve ser um inteiro
            if pontos_vida <= self.pontos_vida_max: # Não pode ser um valor maior que o que está em 'pontos_vida_max'
                if pontos_vida >= 0: # Não pode ser um valor negativo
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
        return self._ataque

    @ataque.setter
    def ataque(self, ataque) -> None:
        if isinstance(ataque, int): # Deve ser um inteiro
            if ataque >= 0: # Não pode ser valor negativo
                self._ataque = ataque
            else:
                raise CodeQuestErro("O atributo 'ataque' do personagem não pode ser negativo")
        else:
            raise CodeQuestErro("O atributo 'ataque' do personagem deve ser do tipo 'int'")

    @property
    def defesa(self) -> int:
        return self._defesa

    @defesa.setter
    def defesa(self, defesa) -> None:
        if isinstance(defesa, int): # Deve ser um inteiro
            if defesa >= 0: # Não pode ser valor negativo
                self._defesa = defesa
            else:
                raise CodeQuestErro("O atributo 'defesa' do personagem não pode ser negativo")
        else:
            raise CodeQuestErro("O atributo 'defesa' do personagem deve ser do tipo 'int'")

    @property
    def vivo(self) -> bool:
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
        if pontos_vida is None: # Caso não seja passado o argumento 'pontos_vida'
            self.pontos_vida = self.pontos_vida_max
        elif pontos_vida > self.pontos_vida_max: # Se 'pontos_vida' for maior que 'pontos_vida_max', então o personagem ficará com a quantidade máxima
            self.pontos_vida = self.pontos_vida_max
        else:
            self.pontos_vida = pontos_vida
        self._vivo = True # Revive o personagem

    @abstractmethod
    def atacar(self):
        pass

    @abstractmethod
    def defender(self):
        pass
