from datetime import date


class Abastecimento:

    # Lista que armazena os abastecimentos registados
    __historico: list["Abastecimento"] = []

    # CONSTRUTOR
    def __init__(
        self,
        id_abastecimento: int,
        data_abastecimento: date,
        preco_litro: float,
        kilometragem: float,
        litros: float,
        tipo_combustivel: str,
        nome_posto_abast: str,
        custo_total: float | None = None
    ) -> None:

        # Inicialização dos atributos privados
        self.__id_abastecimento: int = id_abastecimento
        self.__data_abastecimento: date = data_abastecimento
        self.__preco_litro: float = preco_litro
        self.__kilometragem: float = kilometragem
        self.__litros: float = litros
        self.__tipo_combustivel: str = tipo_combustivel
        self.__nome_posto_abast: str = nome_posto_abast

        # Cálculo automático do custo total, caso não seja informado
        if custo_total is None:
            self.__custo_total: float = round(
                self.__preco_litro * self.__litros, 2
            )
        else:
            self.set_custo_total(custo_total)


    # GETTERS

    # Retorna o ID do abastecimento
    def get_id_abastecimento(self) -> int:
        return self.__id_abastecimento

    # Retorna a data do abastecimento
    def get_data_abastecimento(self) -> date:
        return self.__data_abastecimento

    # Retorna o preço por litro
    def get_preco_litro(self) -> float:
        return self.__preco_litro

    # Retorna a quilometragem
    def get_kilometragem(self) -> float:
        return self.__kilometragem

    # Retorna a quantidade de litros
    def get_litros(self) -> float:
        return self.__litros

    # Retorna o tipo de combustível
    def get_tipo_combustivel(self) -> str:
        return self.__tipo_combustivel

    # Retorna o nome do posto de abastecimento
    def get_nome_posto_abast(self) -> str:
        return self.__nome_posto_abast

    # Retorna o custo total
    def get_custo_total(self) -> float:
        return self.__custo_total


    # SETTERS

    # Valida e altera o ID do abastecimento
    def set_id_abastecimento(self, valor: int) -> None:

        if not isinstance(valor, int) or isinstance(valor, bool):
            raise TypeError("O ID deve ser um número inteiro.")

        if valor <= 0:
            raise ValueError("ID de abastecimento inválido.")

        self.__id_abastecimento: int = valor

    # Valida e altera a data do abastecimento
    def set_data_abastecimento(self, valor: date) -> None:

        if not isinstance(valor, date):
            raise TypeError(
                "A data do abastecimento deve ser do tipo date."
            )

        self.__data_abastecimento: date = valor

    # Valida e altera o preço por litro
    def set_preco_litro(self, valor: float) -> None:

        if not isinstance(valor, (int, float)) or isinstance(valor, bool):
            raise TypeError("O preço por litro deve ser numérico.")

        if valor <= 0:
            raise ValueError("Preço por litro inválido.")

        self.__preco_litro: float = float(valor)

        # Recalcula o custo total
        self.__custo_total: float = round(
            self.__preco_litro * self.__litros, 2
        )

    # Valida e altera a quilometragem
    def set_kilometragem(self, valor: float) -> None:

        if not isinstance(valor, (int, float)) or isinstance(valor, bool):
            raise TypeError("A quilometragem deve ser numérica.")

        if valor < 0:
            raise ValueError(
                "A quilometragem não pode ser negativa."
            )

        self.__kilometragem: float = float(valor)

    # Valida e altera a quantidade de litros
    def set_litros(self, valor: float) -> None:

        if not isinstance(valor, (int, float)) or isinstance(valor, bool):
            raise TypeError("A quantidade de litros deve ser numérica.")

        if valor <= 0:
            raise ValueError(
                "A quantidade de litros deve ser maior que zero."
            )

        self.__litros: float = float(valor)

        # Recalcula o custo total
        self.__custo_total: float = round(
            self.__preco_litro * self.__litros, 2
        )

    # Valida e altera o tipo de combustível
    def set_tipo_combustivel(self, valor: str) -> None:

        if not isinstance(valor, str):
            raise TypeError(
                "O tipo de combustível deve ser uma string."
            )

        if not valor.strip():
            raise ValueError(
                "O tipo de combustível não pode estar vazio."
            )

        self.__tipo_combustivel: str = valor.strip()

    # Valida e altera o nome do posto
    def set_nome_posto_abast(self, valor: str) -> None:

        if not isinstance(valor, str):
            raise TypeError("O nome do posto deve ser uma string.")

        if not valor.strip():
            raise ValueError(
                "O nome do posto não pode estar vazio."
            )

        self.__nome_posto_abast: str = valor.strip()

    # Valida e altera o custo total
    def set_custo_total(self, valor: float) -> None:

        if not isinstance(valor, (int, float)) or isinstance(valor, bool):
            raise TypeError("O custo total deve ser numérico.")

        if valor < 0:
            raise ValueError("O custo total não pode ser negativo.")

        self.__custo_total: float = round(float(valor), 2)


    # MÉTODOS OPERACIONAIS

    # Regista o abastecimento no histórico
    def registar_abastecimento(self) -> str:

        # Adiciona o objecto ao histórico
        if self not in Abastecimento.__historico:
            Abastecimento.__historico.append(self)

        return "Abastecimento registado com sucesso."

    # Consulta um abastecimento através do seu ID
    @classmethod
    def consultar_abastecimento(
        cls, id_abastecimento: int
    ) -> "Abastecimento | None":

        for item in cls.__historico:
            if item.__id_abastecimento == id_abastecimento:
                return item

        return None

    # Permite editar todos os atributos do abastecimento
    def editar_abastecimento(
        self,
        id_abastecimento: int | None = None,
        data_abastecimento: date | None = None,
        preco_litro: float | None = None,
        kilometragem: float | None = None,
        litros: float | None = None,
        tipo_combustivel: str | None = None,
        nome_posto_abast: str | None = None,
        custo_total: float | None = None
    ) -> str:

        # Cada atributo só é alterado se for fornecido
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

        # O custo total é alterado por último
        if custo_total is not None:
            self.set_custo_total(custo_total)

        return "Dados do abastecimento actualizados com sucesso."

    # Consulta todos os abastecimentos registados
    @classmethod
    def consultar_historico_abast(cls) -> list["Abastecimento"]:
        return list(cls.__historico)

    # Retorna o formulário do abastecimento
    def imprimir_formulario_abast(self) -> str:
        return str(self)

    # Representação textual do objecto
    def __str__(self) -> str:
        return (
            f"===== FORMULÁRIO DE ABASTECIMENTO =====\n"
            f"ID do abastecimento: {self.__id_abastecimento}\n"
            f"Data: {self.__data_abastecimento.strftime('%d/%m/%Y')}\n"
            f"Posto de abastecimento: {self.__nome_posto_abast}\n"
            f"Tipo de combustível: {self.__tipo_combustivel}\n"
            f"Quilometragem: {self.__kilometragem:.2f} km\n"
            f"Preço por litro: {self.__preco_litro:.2f} Kz\n"
            f"Quantidade de litros: {self.__litros:.2f} L\n"
            f"Custo total: {self.__custo_total:.2f} Kz\n"
            f"======================================="
        )


