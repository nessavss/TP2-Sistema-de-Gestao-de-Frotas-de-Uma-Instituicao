from datetime import date


class Manutencao:
    __historico: list["Manutencao"] = []

    def __init__(
        self,
        id_manutencao: int,
        data_manutencao: date,
        local_manutencao: str,
        nome_oficina: str,
        custo: float,
        tipo_manutencao: str,
        prox_revisao: date,
        descricao: str,
        id_autocarro: int | None = None,
        id_motorista: int | None = None,
    ) -> None:
        self.__id_autocarro = None
        self.__id_motorista = None

        self.set_id_manutencao(id_manutencao)
        self.set_data_manutencao(data_manutencao)
        self.set_local_manutencao(local_manutencao)
        self.set_nome_oficina(nome_oficina)
        self.set_custo(custo)
        self.set_tipo_manutencao(tipo_manutencao)
        self.set_prox_revisao(prox_revisao)
        self.set_descricao(descricao)
        self.set_id_autocarro(id_autocarro)
        self.set_id_motorista(id_motorista)

    @staticmethod
    def __texto(valor: str, campo: str) -> str:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError(f"{campo} não pode estar vazio.")
        return valor.strip()

    # GETTERS
    def get_id_manutencao(self) -> int:
        return self.__id_manutencao

    def get_data_manutencao(self) -> date:
        return self.__data_manutencao

    def get_local_manutencao(self) -> str:
        return self.__local_manutencao

    def get_nome_oficina(self) -> str:
        return self.__nome_oficina

    def get_custo(self) -> float:
        return self.__custo

    def get_tipo_manutencao(self) -> str:
        return self.__tipo_manutencao

    def get_prox_revisao(self) -> date:
        return self.__prox_revisao

    def get_descricao(self) -> str:
        return self.__descricao

    def get_id_autocarro(self) -> int | None:
        return self.__id_autocarro

    def get_id_motorista(self) -> int | None:
        return self.__id_motorista

    # SETTERS
    def set_id_manutencao(self, valor: int) -> None:
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValueError("ID de manutenção inválido.")
        for item in Manutencao.__historico:
            if item is not self and item.__id_manutencao == valor:
                raise ValueError("Já existe uma manutenção com este ID.")
        self.__id_manutencao = valor

    def set_data_manutencao(self, valor: date) -> None:
        if not isinstance(valor, date):
            raise TypeError("A data da manutenção deve ser do tipo date.")
        self.__data_manutencao = valor

    def set_local_manutencao(self, valor: str) -> None:
        self.__local_manutencao = self.__texto(valor, "Local da manutenção")

    def set_nome_oficina(self, valor: str) -> None:
        self.__nome_oficina = self.__texto(valor, "Nome da oficina")

    def set_custo(self, valor: float) -> None:
        if not isinstance(valor, (int, float)) or isinstance(valor, bool) or valor < 0:
            raise ValueError("O custo não pode ser negativo.")
        self.__custo = float(valor)

    def set_tipo_manutencao(self, valor: str) -> None:
        self.__tipo_manutencao = self.__texto(valor, "Tipo de manutenção")

    def set_prox_revisao(self, valor: date) -> None:
        if not isinstance(valor, date):
            raise TypeError("A próxima revisão deve ser do tipo date.")
        self.__prox_revisao = valor

    def set_descricao(self, valor: str) -> None:
        self.__descricao = self.__texto(valor, "Descrição")

    def set_id_autocarro(self, valor: int | None) -> None:
        if valor is not None and (
            not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0
        ):
            raise ValueError("ID do autocarro inválido.")
        self.__id_autocarro = valor

    def set_id_motorista(self, valor: int | None) -> None:
        if valor is not None and (
            not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0
        ):
            raise ValueError("ID do motorista inválido.")
        self.__id_motorista = valor

    # MÉTODOS OPERACIONAIS
    def registar_manutencao(self) -> None:
        existente = Manutencao.consultar_manutencao(self.__id_manutencao)
        if existente is not None and existente is not self:
            raise ValueError("Já existe uma manutenção com este ID.")
        if self not in Manutencao.__historico:
            Manutencao.__historico.append(self)

    @classmethod
    def consultar_manutencao(cls, id_manutencao: int) -> "Manutencao | None":
        for item in cls.__historico:
            if item.__id_manutencao == id_manutencao:
                return item
        return None

    def editar_manutencao(
        self,
        custo: float | None = None,
        descricao: str | None = None,
        prox_revisao: date | None = None,
    ) -> None:
        if custo is not None:
            self.set_custo(custo)
        if descricao is not None:
            self.set_descricao(descricao)
        if prox_revisao is not None:
            self.set_prox_revisao(prox_revisao)

    @classmethod
    def consultar_historico_manut(
        cls, id_autocarro: int | None = None
    ) -> list["Manutencao"]:
        if id_autocarro is None:
            return list(cls.__historico)
        return [
            item for item in cls.__historico
            if item.__id_autocarro == id_autocarro
        ]

    def imprimir_formulario_manut(self) -> str:
        texto = str(self)
        print(texto)
        return texto

    def __str__(self) -> str:
        return (
            f"[Manutenção #{self.__id_manutencao}] "
            f"{self.__nome_oficina} ({self.__tipo_manutencao}) "
            f"- {self.__custo:.2f}"
        )