from datetime import time


class Rota:

    # MÉTODO CONSTRUTOR
    def __init__(
            self,
            id_rota: int,
            origem: str,
            destino: str,
            duracao: int,
            distancia: float,
            estado_rota: str,
            hora_partida: time,
            hora_chegada: time
    ) -> None:

        # Inicialização dos atributos privados
        self.__id_rota: int = id_rota
        self.__origem: str = origem
        self.__destino: str = destino
        self.__duracao: int = duracao
        self.__distancia: float = distancia
        self.__estado_rota: str = estado_rota
        self.__hora_partida: time = hora_partida
        self.__hora_chegada: time = hora_chegada

    # GETTERS
    def get_id_rota(self) -> int:
        return self.__id_rota

    def get_origem(self) -> str:
        return self.__origem

    def get_destino(self) -> str:
        return self.__destino

    def get_duracao(self) -> int:
        return self.__duracao

    def get_distancia(self) -> float:
        return self.__distancia

    def get_estado_rota(self) -> str:
        return self.__estado_rota

    def get_hora_partida(self) -> time:
        return self.__hora_partida

    def get_hora_chegada(self) -> time:
        return self.__hora_chegada

    # SETTERS

    def set_id_rota(self, valor: int) -> None:
        # Verifica se o ID é um número maior que 0
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValueError("ID da rota inválido.")

        self.__id_rota: int = valor

    def set_origem(self, valor: str) -> None:
        # Verifica se a origem é uma string não vazia
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("A origem não pode estar vazia.")

        self.__origem: str = valor.strip()

    def set_destino(self, valor: str) -> None:
        # Verifica se o destino é uma string não vazia
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O destino não pode estar vazio.")

        self.__destino: str = valor.strip()

    def set_duracao(self, valor: int) -> None:
        # Verifica se a duração é um número inteiro não negativo
        if not isinstance(valor, int) or isinstance(valor, bool) or valor < 0:
            raise ValueError("A duração não pode ser negativa.")

        self.__duracao: int = valor

    def set_distancia(self, valor: float) -> None:
        # Verifica se a distância é numérica e não negativa
        if not isinstance(valor, (int, float)) or isinstance(valor, bool) or valor < 0:
            raise ValueError("A distância não pode ser negativa.")

        self.__distancia: float = float(valor)

    def set_estado_rota(self, valor: str) -> None:
        # Verifica se o estado da rota não está vazio
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O estado da rota não pode estar vazio.")

        self.__estado_rota: str = valor.strip()

    def set_hora_partida(self, valor: time) -> None:
        # Verifica se a hora de partida é do tipo time
        if not isinstance(valor, time):
            raise TypeError("A hora de partida deve ser do tipo time.")

        self.__hora_partida: time = valor

    def set_hora_chegada(self, valor: time) -> None:
        # Verifica se a hora de chegada é do tipo time
        if not isinstance(valor, time):
            raise TypeError("A hora de chegada deve ser do tipo time.")

        self.__hora_chegada: time = valor


    # MÉTODOS OPERACIONAIS

    def Cadastrar_rota(self) -> str:
        # Retorna uma mensagem de confirmação do cadastro da rota
        return f"Rota de {self.__origem} para {self.__destino} cadastrada com sucesso."

    def Consultar_rota(self) -> str:
        # Apresenta os dados da rota
        return (
            f"ID da rota: {self.__id_rota}\n"
            f"Origem: {self.__origem}\n"
            f"Destino: {self.__destino}\n"
            f"Duração: {self.__duracao} minutos\n"
            f"Distância: {self.__distancia} km\n"
            f"Estado da rota: {self.__estado_rota}\n"
            f"Hora de partida: {self.__hora_partida.strftime('%H:%M')}\n"
            f"Hora de chegada: {self.__hora_chegada.strftime('%H:%M')}"
        )

    def Editar_rota(
        self,
        origem: str | None = None,
        destino: str | None = None,
        duracao: int | None = None,
        distancia: float | None = None,
        estado_rota: str | None = None,
        hora_partida: time | None = None,
        hora_chegada: time | None = None
    ) -> str:

        # Actualiza apenas os atributos cujos valores foram fornecidos
        if origem is not None:
            self.set_origem(origem)

        if destino is not None:
            self.set_destino(destino)

        if duracao is not None:
            self.set_duracao(duracao)

        if distancia is not None:
            self.set_distancia(distancia)

        if estado_rota is not None:
            self.set_estado_rota(estado_rota)

        if hora_partida is not None:
            self.set_hora_partida(hora_partida)

        if hora_chegada is not None:
            self.set_hora_chegada(hora_chegada)

        return "Dados da rota actualizados com sucesso."

    def Eliminar_rota(self) -> str:
        # Retorna uma mensagem referente ao pedido de eliminação da rota
        return f"Pedido de eliminação da rota {self.__id_rota}."

    # MÉTODO STR
    # Permite apresentar os dados da rota através de print(objeto)

    def __str__(self) -> str:
        return self.Consultar_rota()
