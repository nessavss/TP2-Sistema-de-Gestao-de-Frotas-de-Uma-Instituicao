
from datetime import time
from paragem import Paragem


class Rota:
    __historico: list["Rota"] = []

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

        self.set_id_rota(id_rota)
        self.set_origem(origem)
        self.set_destino(destino)
        self.set_duracao(duracao)
        self.set_distancia(distancia)
        self.set_estado_rota(estado_rota)
        self.set_hora_partida(hora_partida)
        self.set_hora_chegada(hora_chegada)

        self.__paragens: list[Paragem] = []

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

    def get_paragens(self) -> list[Paragem]:
        return self.__paragens.copy()

    # SETTERS
    def set_id_rota(self, valor: int) -> None:
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValueError("ID de rota inválido.")

        for item in Rota.__historico:
            if item is not self and item.__id_rota == valor:
                raise ValueError("Já existe uma rota com este ID.")

        self.__id_rota = valor

    def set_origem(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("A origem não pode estar vazia.")

        self.__origem = valor.strip()

    def set_destino(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O destino não pode estar vazio.")

        self.__destino = valor.strip()

    def set_duracao(self, valor: int) -> None:
        if not isinstance(valor, int) or isinstance(valor, bool) or valor < 0:
            raise ValueError("A duração não pode ser negativa.")

        self.__duracao = valor

    def set_distancia(self, valor: float) -> None:
        if (
            not isinstance(valor, (int, float))
            or isinstance(valor, bool)
            or valor < 0
        ):
            raise ValueError("A distância não pode ser negativa.")

        self.__distancia = float(valor)

    def set_estado_rota(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O estado da rota não pode estar vazio.")

        self.__estado_rota = valor.strip()

    def set_hora_partida(self, valor: time) -> None:
        if not isinstance(valor, time):
            raise TypeError("A hora de partida deve ser do tipo time.")

        self.__hora_partida = valor

    def set_hora_chegada(self, valor: time) -> None:
        if not isinstance(valor, time):
            raise TypeError("A hora de chegada deve ser do tipo time.")

        self.__hora_chegada = valor

    # GESTÃO DAS PARAGENS
    def adicionar_paragem(self, paragem: Paragem) -> None:
        if not isinstance(paragem, Paragem):
            raise TypeError("Deve ser fornecido um objeto da classe Paragem.")

        if paragem not in self.__paragens:
            self.__paragens.append(paragem)

    def remover_paragem(self, id_paragem: int) -> None:
        for paragem in self.__paragens:
            if paragem.get_id_paragem() == id_paragem:
                self.__paragens.remove(paragem)
                return

        raise ValueError("Paragem não encontrada nesta rota.")

    # MÉTODOS OPERACIONAIS
    def cadastrar_rota(self) -> None:
        existente = Rota.consultar_rota(self.__id_rota)

        if existente is not None and existente is not self:
            raise ValueError("Já existe uma rota com este ID.")

        if self not in Rota.__historico:
            Rota.__historico.append(self)

    @classmethod
    def consultar_rota(cls, id_rota: int) -> "Rota | None":
        for item in cls.__historico:
            if item.__id_rota == id_rota:
                return item

        return None

    def editar_rota(
        self,
        origem: str | None = None,
        destino: str | None = None,
        duracao: int | None = None,
        distancia: float | None = None,
        estado_rota: str | None = None,
        hora_partida: time | None = None,
        hora_chegada: time | None = None
    ) -> None:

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

    def eliminar_rota(self) -> None:
        if self in Rota.__historico:
            Rota.__historico.remove(self)

    @classmethod
    def consultar_historico_rotas(cls) -> list["Rota"]:
        return list(cls.__historico)

    def __str__(self) -> str:
        texto_paragens = "\n".join(
            f"  - {paragem.get_nome()} "
            f"(Ordem: {paragem.get_ordem_paragem()})"
            for paragem in self.__paragens
        )

        if not texto_paragens:
            texto_paragens = "  Nenhuma paragem associada."

        return (
            f"========== DADOS DA ROTA ==========\n"
            f"ID da rota: {self.__id_rota}\n"
            f"Origem: {self.__origem}\n"
            f"Destino: {self.__destino}\n"
            f"Duração: {self.__duracao} minutos\n"
            f"Distância: {self.__distancia:.2f} km\n"
            f"Estado: {self.__estado_rota}\n"
            f"Hora de partida: {self.__hora_partida.strftime('%H:%M')}\n"
            f"Hora de chegada: {self.__hora_chegada.strftime('%H:%M')}\n"
            f"Paragens:\n{texto_paragens}\n"
            f"==================================="
        )
