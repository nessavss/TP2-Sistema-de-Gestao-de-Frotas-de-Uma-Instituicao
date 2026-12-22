from datetime import date


class Manutencao:

    # Lista que armazena o histórico das manutenções registadas
    __historico: list["Manutencao"] = []

    # CONSTRUTOR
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
    ) -> None:

        # Inicialização directa dos atributos privados
        self.__id_manutencao: int = id_manutencao
        self.__data_manutencao: date = data_manutencao
        self.__local_manutencao: str = local_manutencao
        self.__nome_oficina: str = nome_oficina
        self.__custo: float = custo
        self.__tipo_manutencao: str = tipo_manutencao
        self.__prox_revisao: date = prox_revisao
        self.__descricao: str = descricao

    # MÉTODO AUXILIAR PARA VALIDAR TEXTOS
    @staticmethod
    def __texto(valor: str, campo: str) -> str:
        # Verifica se o valor é uma string e se não está vazio
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError(f"{campo} não pode estar vazio.")

        # Remove os espaços desnecessários no início e no fim
        return valor.strip()

    # GETTERS
    # Métodos responsáveis por devolver os valores dos atributos privados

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

    # SETTERS
    # Métodos responsáveis por validar e alterar os atributos privados

    def set_id_manutencao(self, valor: int) -> None:
        # Verifica se o ID é um número inteiro positivo
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValueError("ID de manutenção inválido.")

        self.__id_manutencao: int = valor

    def set_data_manutencao(self, valor: date) -> None:
        # Verifica se a data recebida é do tipo date
        if not isinstance(valor, date):
            raise TypeError("A data da manutenção deve ser do tipo date.")

        self.__data_manutencao: date = valor

    def set_local_manutencao(self, valor: str) -> None:
        # Valida e actualiza o local onde foi realizada a manutenção
        self.__local_manutencao: str = self.__texto(valor, "Local da manutenção")

    def set_nome_oficina(self, valor: str) -> None:
        # Valida e actualiza o nome da oficina
        self.__nome_oficina: str = self.__texto(valor, "Nome da oficina")

    def set_custo(self, valor: float) -> None:
        # Verifica se o custo é numérico e não é negativo
        if not isinstance(valor, (int, float)) or isinstance(valor, bool) or valor < 0:
            raise ValueError("O custo não pode ser negativo.")

        self.__custo: float = float(valor)

    def set_tipo_manutencao(self, valor: str) -> None:
        # Valida e actualiza o tipo de manutenção
        self.__tipo_manutencao: str = self.__texto(valor, "Tipo de manutenção")

    def set_prox_revisao(self, valor: date) -> None:
        # Verifica se a próxima revisão é do tipo date
        if not isinstance(valor, date):
            raise TypeError("A próxima revisão deve ser do tipo date.")

        self.__prox_revisao: date = valor

    def set_descricao(self, valor: str) -> None:
        # Valida e actualiza a descrição da manutenção
        self.__descricao: str = self.__texto(valor, "Descrição")

    # MÉTODOS OPERACIONAIS

    # Regista a manutenção no histórico
    def registar_manutencao(self) -> str:

        # Adiciona a manutenção ao histórico caso ainda não esteja registada
        if self not in Manutencao.__historico:
            Manutencao.__historico.append(self)

        return "Manutenção registada com sucesso."

    # Consulta uma manutenção através do seu ID
    @classmethod
    def consultar_manutencao(cls, id_manutencao: int) -> "Manutencao | None":

        # Percorre o histórico à procura do ID indicado
        for item in cls.__historico:
            if item.__id_manutencao == id_manutencao:
                return item

        # Devolve None caso não encontre a manutenção
        return None

    # Permite alterar os atributos da manutenção
    def editar_manutencao(
        self,
        id_manutencao: int | None = None,
        data_manutencao: date | None = None,
        local_manutencao: str | None = None,
        nome_oficina: str | None = None,
        custo: float | None = None,
        tipo_manutencao: str | None = None,
        prox_revisao: date | None = None,
        descricao: str | None = None,
    ) -> str:

        # Altera o ID, caso seja fornecido
        if id_manutencao is not None:
            self.set_id_manutencao(id_manutencao)

        # Altera a data da manutenção, caso seja fornecida
        if data_manutencao is not None:
            self.set_data_manutencao(data_manutencao)

        # Altera o local da manutenção, caso seja fornecido
        if local_manutencao is not None:
            self.set_local_manutencao(local_manutencao)

        # Altera o nome da oficina, caso seja fornecido
        if nome_oficina is not None:
            self.set_nome_oficina(nome_oficina)

        # Altera o custo, caso seja fornecido
        if custo is not None:
            self.set_custo(custo)

        # Altera o tipo de manutenção, caso seja fornecido
        if tipo_manutencao is not None:
            self.set_tipo_manutencao(tipo_manutencao)

        # Altera a data da próxima revisão, caso seja fornecida
        if prox_revisao is not None:
            self.set_prox_revisao(prox_revisao)

        # Altera a descrição, caso seja fornecida
        if descricao is not None:
            self.set_descricao(descricao)

        return "Dados da manutenção actualizados com sucesso."

    # Devolve uma cópia da lista com todas as manutenções registadas
    @classmethod
    def consultar_historico_manut(cls) -> list["Manutencao"]:
        return list(cls.__historico)

    # Devolve os dados da manutenção em formato de formulário
    def imprimir_formulario_manut(self) -> str:
        return str(self)

    # Representação textual dos dados da manutenção
    def __str__(self) -> str:
        return (
            f"\n===== DADOS DA MANUTENÇÃO =====\n"
            f"ID da manutenção: {self.__id_manutencao}\n"
            f"Data da manutenção: {self.__data_manutencao.strftime('%d/%m/%Y')}\n"
            f"Local da manutenção: {self.__local_manutencao}\n"
            f"Nome da oficina: {self.__nome_oficina}\n"
            f"Custo: {self.__custo:.2f} Kz\n"
            f"Tipo de manutenção: {self.__tipo_manutencao}\n"
            f"Próxima revisão: {self.__prox_revisao.strftime('%d/%m/%Y')}\n"
            f"Descrição: {self.__descricao}\n"
        )

