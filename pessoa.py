
from datetime import date


class Pessoa:

    # CONSTRUTOR
    def __init__(self, id_pessoa: int,nome: str,morada: str,telefone: str,data_nasc: date,idade: int,nro_BI: str,email: str):
        self.__id_pessoa: int = id_pessoa
        self.__nome: str = nome
        self.__morada: str = morada
        self.__telefone: str = telefone
        self.__data_nasc: date = data_nasc
        self.set_idade(idade)
        self.__nro_BI: str = nro_BI
        self.__email: str = email

    # GETTERS

    def get_id_pessoa(self) -> int:
        return self.__id_pessoa

    def get_nome(self) -> str:
        return self.__nome

    def get_morada(self) -> str:
        return self.__morada

    def get_telefone(self) -> str:
        return self.__telefone

    def get_data_nasc(self) -> date:
        return self.__data_nasc

    def get_idade(self) -> int:
        return self.__idade

    def get_nro_BI(self) -> str:
        return self.__nro_BI

    def get_email(self) -> str:
        return self.__email

    # SETTERS

    def set_id_pessoa(self, id_pessoa: int) -> None:
        if id_pessoa <= 0:
            raise ValueError("O ID inválido")
        self.__id_pessoa = id_pessoa

    def set_nome(self, nome: str) -> None:
        if not nome.strip():
            raise ValueError("O nome não pode estar vazio.")
        self.__nome = nome

    def set_morada(self, morada: str) -> None:
        if not morada.strip():
            raise ValueError("A morada não pode estar vazia.")
        self.__morada = morada

    def set_telefone(self, telefone: str) -> None:
        if not telefone.strip():
            raise ValueError("O telefone não pode estar vazio.")
        self.__telefone = telefone

    def set_data_nasc(self, data_nasc: date) -> None:
        if type(data_nasc) is not date:
            raise TypeError("A data de nascimento deve ser do tipo date. Ex: date(2005,8,20)")

        if data_nasc > date.today():
            raise ValueError("A data de nascimento não pode ser futura.")

        self.__data_nasc = data_nasc

    def set_idade(self, idade: int) -> None:
        if idade < 0:
            raise ValueError("A idade não pode ser negativa.")

        hoje = date.today()
        idade_calculada = hoje.year - self.__data_nasc.year

        if (hoje.month, hoje.day) < (self.__data_nasc.month, self.__data_nasc.day):
            idade_calculada -= 1

        if idade != idade_calculada:
            raise ValueError("A idade não corresponde à data de nascimento.")

        self.__idade = idade

    def set_nro_BI(self, nro_BI: str) -> None:
        if not nro_BI.strip():
            raise ValueError("O número do BI não pode estar vazio.")
        self.__nro_BI = nro_BI

    def set_email(self, email: str) -> None:
        if "@" not in email or "." not in email.split("@")[-1]:
            raise ValueError("Introduza um endereço de email válido.")
        self.__email = email

    # MÉTODOS OPERACIONAIS

    def cadastrar_pessoa(self) -> str:
        return f"Pessoa {self.__nome} cadastrada com sucesso."

    def consultarDados(self) -> str:
        return (
            f"ID: {self.__id_pessoa}\n"
            f"Nome: {self.__nome}\n"
            f"Morada: {self.__morada}\n"
            f"Telefone: {self.__telefone}\n"
            f"Data de nascimento: {self.__data_nasc}\n"
            f"Idade: {self.__idade}\n"
            f"Número do BI: {self.__nro_BI}\n"
            f"Email: {self.__email}"
        )

    def editarDados(self, nome: str | None = None, morada: str | None = None, telefone: str | None = None, data_nasc: date | None = None, nro_BI: str | None = None, email: str | None = None) -> str:

        if nome is not None:
            self.set_nome(nome)

        if morada is not None:
            self.set_morada(morada)

        if telefone is not None:
            self.set_telefone(telefone)

        if data_nasc is not None:
            self.set_data_nasc(data_nasc)

        if nro_BI is not None:
            self.set_nro_BI(nro_BI)

        if email is not None:
            self.set_email(email)

        return "Dados da pessoa actualizados com sucesso."

    def Eliminar_pessoa(self) -> str:
        return f"Pedido de eliminação da pessoa {self.__nome}."

    # MÉTODO ESPECIAL

    def __str__(self) -> str:
        return self.consultarDados()
