class Instituicao:

    # CONSTRUTOR
    # Inicializa os atributos privados da instituição.
    def __init__(
        self,
        id_instituicao: int,
        nome: str,
        localizacao: str,
        contacto: str,
        nif: str,
        email: str
    ) -> None:

        self.__id_instituicao: int = id_instituicao
        self.__nome: str = nome
        self.__localizacao: str = localizacao
        self.__contacto: str = contacto
        self.__nif: str = nif
        self.__email: str = email

    # GETTERS
    # Permitem consultar os valores dos atributos privados.

    def get_id_instituicao(self) -> int:
        return self.__id_instituicao

    def get_nome(self) -> str:
        return self.__nome

    def get_localizacao(self) -> str:
        return self.__localizacao

    def get_contacto(self) -> str:
        return self.__contacto

    def get_nif(self) -> str:
        return self.__nif

    def get_email(self) -> str:
        return self.__email

    # SETTERS
    # Permitem alterar os atributos privados, mediante validações.

    def set_id_instituicao(self, id_instituicao: int) -> None:
        # Verifica se o ID é um número inteiro positivo.
        if not isinstance(id_instituicao, int) or isinstance(id_instituicao, bool) or id_instituicao <= 0:
            raise ValueError("O ID deve ser um inteiro positivo.")

        self.__id_instituicao = id_instituicao

    def set_nome(self, nome: str) -> None:
        # Verifica se o nome é um texto válido e não está vazio.
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("O nome não pode estar vazio.")

        self.__nome = nome.strip()

    def set_localizacao(self, localizacao: str) -> None:
        # Verifica se a localização foi preenchida.
        if not isinstance(localizacao, str) or not localizacao.strip():
            raise ValueError("A localização é obrigatória.")

        self.__localizacao = localizacao.strip()

    def set_contacto(self, contacto: str) -> None:
        # Verifica se o contacto foi preenchido.
        if not isinstance(contacto, str) or not contacto.strip():
            raise ValueError("O contacto é obrigatório.")

        self.__contacto = contacto.strip()

    def set_nif(self, nif: str) -> None:
        # Verifica se o NIF foi preenchido.
        if not isinstance(nif, str) or not nif.strip():
            raise ValueError("O NIF é obrigatório.")

        self.__nif = nif.strip()

    def set_email(self, email: str) -> None:
        # Verifica se o email contém os caracteres básicos exigidos.
        if not isinstance(email, str) or "@" not in email or "." not in email:
            raise ValueError("Endereço de email inválido.")

        self.__email = email.strip()

    # MÉTODOS OPERACIONAIS DEFINIDOS NO UML

    # Cadastra a instituição e devolve uma mensagem de confirmação.
    def cadastrar_instituicao(self) -> str:
        return f"Instituição {self.__nome} cadastrada com sucesso."

    # Permite editar os dados da instituição.
    # Os parâmetros são opcionais: apenas os atributos recebidos serão alterados.
    def editar_dados_instituicao(
        self,
        nome: str | None = None,
        localizacao: str | None = None,
        contacto: str | None = None,
        nif: str | None = None,
        email: str | None = None
    ) -> str:

        # Altera o nome, caso tenha sido fornecido.
        if nome is not None:
            self.set_nome(nome)

        # Altera a localização, caso tenha sido fornecida.
        if localizacao is not None:
            self.set_localizacao(localizacao)

        # Altera o contacto, caso tenha sido fornecido.
        if contacto is not None:
            self.set_contacto(contacto)

        # Altera o NIF, caso tenha sido fornecido.
        if nif is not None:
            self.set_nif(nif)

        # Altera o email, caso tenha sido fornecido.
        if email is not None:
            self.set_email(email)

        return "Dados da instituição actualizados com sucesso."

    # Consulta e devolve todos os dados da instituição num dicionário.
    def consultar_instituicao(self) -> dict:
        return {
            "ID": self.__id_instituicao,
            "Nome": self.__nome,
            "Localização": self.__localizacao,
            "Contacto": self.__contacto,
            "NIF": self.__nif,
            "Email": self.__email
        }

    # Devolve uma representação textual com todos os dados da instituição.
    def __str__(self) -> str:
        return (
            f"\n===== DADOS DA INSTITUIÇÃO =====\n"
            f"ID: {self.__id_instituicao}\n"
            f"Nome: {self.__nome}\n"
            f"Localização: {self.__localizacao}\n"
            f"Contacto: {self.__contacto}\n"
            f"NIF: {self.__nif}\n"
            f"Email: {self.__email}\n"
        )
