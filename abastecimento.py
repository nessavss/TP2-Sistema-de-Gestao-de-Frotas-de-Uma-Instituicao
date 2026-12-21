from datetime import date


class Abastecimento:
    __historico: list["Abastecimento"] = []

    def __init__(
        self,
        id_abastecimento: int,
        data_abastecimento: date,
        preco_litro: float,
        kilometragem: float,
        litros: float,
        tipo_combustivel: str,
        nome_posto_abast: str,
        id_autocarro: int,
        id_motorista: int,
        custo_total: float | None = None
    ) -> None:

        self.set_id_abastecimento(id_abastecimento)
        self.set_data_abastecimento(data_abastecimento)
        self.set_preco_litro(preco_litro)
        self.set_kilometragem(kilometragem)
        self.set_litros(litros)
        self.set_tipo_combustivel(tipo_combustivel)
        self.set_nome_posto_abast(nome_posto_abast)

        if custo_total is None:
            self.__custo_total = round(
                self.__preco_litro * self.__litros, 2
            )
        else:
            self.set_custo_total(custo_total)

        self.set_id_autocarro(id_autocarro)
        self.set_id_motorista(id_motorista)

    # GETTERS
    def get_id_abastecimento(self) -> int:
        return self.__id_abastecimento

    def get_data_abastecimento(self) -> date:
        return self.__data_abastecimento

    def get_preco_litro(self) -> float:
        return self.__preco_litro

    def get_kilometragem(self) -> float:
        return self.__kilometragem

    def get_litros(self) -> float:
        return self.__litros

    def get_tipo_combustivel(self) -> str:
        return self.__tipo_combustivel

    def get_nome_posto_abast(self) -> str:
        return self.__nome_posto_abast

    def get_custo_total(self) -> float:
        return self.__custo_total

    def get_id_autocarro(self) -> int:
        return self.__id_autocarro

    def get_id_motorista(self) -> int:
        return self.__id_motorista

    # SETTERS
    def set_id_abastecimento(self, valor: int) -> None:
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValueError("ID de abastecimento inválido.")

        for item in Abastecimento.__historico:
            if item is not self and item.__id_abastecimento == valor:
                raise ValueError("Já existe um abastecimento com este ID.")

        self.__id_abastecimento = valor

    def set_data_abastecimento(self, valor: date) -> None:
        if not isinstance(valor, date):
            raise TypeError("A data do abastecimento deve ser do tipo date.")

        self.__data_abastecimento = valor

    def set_preco_litro(self, valor: float) -> None:
        if (
            not isinstance(valor, (int, float))
            or isinstance(valor, bool)
            or valor <= 0
        ):
            raise ValueError("Preço por litro inválido.")

        self.__preco_litro = float(valor)

        if hasattr(self, "_Abastecimento__litros"):
            self.__custo_total = round(
                self.__preco_litro * self.__litros, 2
            )

    def set_kilometragem(self, valor: float) -> None:
        if (
            not isinstance(valor, (int, float))
            or isinstance(valor, bool)
            or valor < 0
        ):
            raise ValueError("A quilometragem não pode ser negativa.")

        self.__kilometragem = float(valor)

    def set_litros(self, valor: float) -> None:
        if (
            not isinstance(valor, (int, float))
            or isinstance(valor, bool)
            or valor <= 0
        ):
            raise ValueError("A quantidade de litros deve ser maior que zero.")

        self.__litros = float(valor)

        if hasattr(self, "_Abastecimento__preco_litro"):
            self.__custo_total = round(
                self.__preco_litro * self.__litros, 2
            )

    def set_tipo_combustivel(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O tipo de combustível não pode estar vazio.")

        self.__tipo_combustivel = valor.strip()

    def set_nome_posto_abast(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O nome do posto não pode estar vazio.")

        self.__nome_posto_abast = valor.strip()

    def set_custo_total(self, valor: float) -> None:
        if (
            not isinstance(valor, (int, float))
            or isinstance(valor, bool)
            or valor < 0
        ):
            raise ValueError("O custo total não pode ser negativo.")

        self.__custo_total = round(float(valor), 2)

    def set_id_autocarro(self, valor: int) -> None:
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValueError("ID do autocarro inválido.")

        self.__id_autocarro = valor

    def set_id_motorista(self, valor: int) -> None:
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValueError("ID do motorista inválido.")

        self.__id_motorista = valor

    # MÉTODOS OPERACIONAIS
    def registar_abastecimento(self) -> None:
        existente = Abastecimento.consultar_abastecimento(
            self.__id_abastecimento
        )

        if existente is not None and existente is not self:
            raise ValueError("Já existe um abastecimento com este ID.")

        if self not in Abastecimento.__historico:
            Abastecimento.__historico.append(self)

    @classmethod
    def consultar_abastecimento(
        cls, id_abastecimento: int
    ) -> "Abastecimento | None":

        for item in cls.__historico:
            if item.__id_abastecimento == id_abastecimento:
                return item

        return None

    def editar_abastecimento(
        self,
        id_abastecimento: int | None = None,
        data_abastecimento: date | None = None,
        preco_litro: float | None = None,
        kilometragem: float | None = None,
        litros: float | None = None,
        tipo_combustivel: str | None = None,
        nome_posto_abast: str | None = None,
        id_autocarro: int | None = None,
        id_motorista: int | None = None
    ) -> None:

        if id_abastecimento is not None:
            self.set_id_abastecimento(id_abastecimento)

        if data_abastecimento is not None:
            self.set_data_abastecimento(data_abastecimento)

        if preco_litro is not None:
            self.set_preco_litro(preco_litro)

        if kilometragem is not None:
            self.set_kilometragem(kilometragem)

        if litros is not None:
            self.set_litros(litros)

        if tipo_combustivel is not None:
            self.set_tipo_combustivel(tipo_combustivel)

        if nome_posto_abast is not None:
            self.set_nome_posto_abast(nome_posto_abast)

        if id_autocarro is not None:
            self.set_id_autocarro(id_autocarro)

        if id_motorista is not None:
            self.set_id_motorista(id_motorista)

    @classmethod
    def consultar_historico_abast(
        cls, id_autocarro: int | None = None
    ) -> list["Abastecimento"]:

        if id_autocarro is None:
            return list(cls.__historico)

        return [
            item for item in cls.__historico
            if item.__id_autocarro == id_autocarro
        ]

    def imprimir_formulario_abast(self) -> str:
        texto = str(self)
        print(texto)
        return texto

    def __str__(self) -> str:
        return (
            f"===== FORMULÁRIO DE ABASTECIMENTO =====\n"
            f"ID do abastecimento: {self.__id_abastecimento}\n"
            f"Data: {self.__data_abastecimento.strftime('%d/%m/%Y')}\n"
            f"ID do autocarro: {self.__id_autocarro}\n"
            f"ID do motorista: {self.__id_motorista}\n"
            f"Posto de abastecimento: {self.__nome_posto_abast}\n"
            f"Tipo de combustível: {self.__tipo_combustivel}\n"
            f"Quilometragem: {self.__kilometragem:.2f} km\n"
            f"Preço por litro: {self.__preco_litro:.2f} Kz\n"
            f"Quantidade de litros: {self.__litros:.2f} L\n"
            f"Custo total: {self.__custo_total:.2f} Kz\n"
            f"======================================="
        )


