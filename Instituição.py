class Instituicao:

    def __init__(self,id_instituicao: int,nome: str,localizacao: str, contacto: str, nif: str,email: str) -> None:

        self.__id_instituicao: int = id_instituicao
        self.__nome: str = nome
        self.__localizacao: str = localizacao
        self.__contacto: str = contacto
        self.__nif: str = nif
        self.__email: str = email

    # GETTERS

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

    def set_id_instituicao(self, id_instituicao: int) -> None:
        if id_instituicao > 0:
            self.__id_instituicao = id_instituicao
        else:
            raise ValueError("O ID deve ser positivo.")

    def set_nome(self, nome: str) -> None:
        if nome.strip():
            self.__nome = nome
        else:
            raise ValueError("O nome não pode estar vazio.")

    def set_localizacao(self, localizacao: str) -> None:
        if localizacao.strip():
            self.__localizacao = localizacao
        else:
            raise ValueError("A localização é obrigatória.")

    def set_contacto(self, contacto: str) -> None:
        if contacto.strip():
            self.__contacto = contacto
        else:
            raise ValueError("O contacto é obrigatório.")

    def set_nif(self, nif: str) -> None:
        if nif.strip():
            self.__nif = nif
        else:
            raise ValueError("O NIF é obrigatório.")

    def set_email(self, email: str) -> None:
        if "@" in email and "." in email:
            self.__email = email
        else:
            raise ValueError("Endereço de email inválido.")

    # MÉTODOS PRINCIPAIS DEFINIDOS NO UML

    def cadastrar_instituicao(self) -> str:
        return f"Instituição {self.__nome} cadastrada com sucesso."

    def editar_dados_instituicao(
            self,
            nome: str = None,
            localizacao: str = None,
            contacto: str = None,
            nif: str = None,
            email: str = None
    ) -> str:

        if nome is not None:
            self.set_nome(nome)

        if localizacao is not None:
            self.set_localizacao(localizacao)

        if contacto is not None:
            self.set_contacto(contacto)

        if nif is not None:
            self.set_nif(nif)

        if email is not None:
            self.set_email(email)

        return "Dados da instituição actualizados com sucesso."

    def consultar_instituicao(self) -> dict:
        return {
            "ID": self.__id_instituicao,
            "Nome": self.__nome,
            "Localização": self.__localizacao,
            "Contacto": self.__contacto,
            "NIF": self.__nif,
            "Email": self.__email
        }

    def __str__(self) -> str:
        return (
            f"Instituição: {self.__nome}\n"
            f"ID: {self.__id_instituicao}\n"
            f"Localização: {self.__localizacao}\n"
            f"Contacto: {self.__contacto}\n"
            f"NIF: {self.__nif}\n"
            f"Email: {self.__email}"
        )


