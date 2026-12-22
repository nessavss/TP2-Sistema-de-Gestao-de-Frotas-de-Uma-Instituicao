class Paragem:

    # MÉTODO CONSTRUTOR
    def __init__(
        self,
        id_paragem: int,
        localizacao: str,
        nome: str,
        ponto_referencia: str,
        ordem_paragem: int
    ) -> None:

        # Inicialização dos atributos privados
        self.__id_paragem: int = id_paragem
        self.__localizacao: str = localizacao
        self.__nome: str = nome
        self.__ponto_referencia: str = ponto_referencia
        self.__ordem_paragem: int = ordem_paragem

    # GETTERS

    def get_id_paragem(self) -> int:
        return self.__id_paragem

    def get_localizacao(self) -> str:
        return self.__localizacao

    def get_nome(self) -> str:
        return self.__nome

    def get_ponto_referencia(self) -> str:
        return self.__ponto_referencia

    def get_ordem_paragem(self) -> int:
        return self.__ordem_paragem

    # SETTERS
    # para alterar os atributos privados após validar os valores recebidos

    def set_id_paragem(self, valor: int) -> None:
        # Verifica se o ID é um número inteiro maior que zero
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValueError("ID inválido.")

        self.__id_paragem: int = valor

    def set_localizacao(self, valor: str) -> None:
        # Verifica se a localização é uma string não vazia
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("Localização inválida.")

        self.__localizacao: str = valor.strip()

    def set_nome(self, valor: str) -> None:
        # Verifica se o nome é uma string não vazia
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("Nome inválido.")

        self.__nome: str = valor.strip()

    def set_ponto_referencia(self, valor: str) -> None:
        # Verifica se o ponto de referência é uma string não vazia
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("Ponto de referência inválido.")

        self.__ponto_referencia: str = valor.strip()

    def set_ordem_paragem(self, valor: int) -> None:
        # Verifica se a ordem é um número inteiro maior que zero
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValueError("Ordem inválida.")

        self.__ordem_paragem: int = valor

    # MÉTODOS OPERACIONAIS

    def cadastrar_paragem(self) -> str:
        # Retorna uma mensagem de confirmação do cadastro da paragem
        return f"Paragem: {self.__nome} cadastrada com sucesso."

    def consultar_paragem(self) -> str:
        # Apresenta os dados da paragem
        return (
            f"ID: {self.__id_paragem} | "
            f"Localização: {self.__localizacao} | "
            f"Nome: {self.__nome} | "
            f"Ponto de referência: {self.__ponto_referencia} | "
            f"Ordem: {self.__ordem_paragem}"
        )

    def editar_paragem(
        self,
        localizacao: str | None = None,
        nome: str | None = None,
        ponto_referencia: str | None = None,
        ordem_paragem: int | None = None
    ) -> str:

        # Actualiza apenas os atributos cujos valores forem fornecidos
        if localizacao is not None:
            self.set_localizacao(localizacao)

        if nome is not None:
            self.set_nome(nome)

        if ponto_referencia is not None:
            self.set_ponto_referencia(ponto_referencia)

        if ordem_paragem is not None:
            self.set_ordem_paragem(ordem_paragem)

        return "Dados da paragem actualizados com sucesso."

    def eliminar_paragem(self) -> str:
        # Retorna uma mensagem referente a eliminação de uma paragem
        return f"Eliminação da paragem {self.__nome}."

    # Para apresentar os dados da paragem através de print(objeto)

    def __str__(self) -> str:
        return self.consultar_paragem()
