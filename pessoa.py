from datetime import date


class Pessoa:

    # Método construtor
    def __init__(self, id_pessoa: int, nome: str, morada: str, telefone: str,
                 data_nasc: date, idade: int, nro_BI: str, email: str):

        # Inicialização dos atributos PrivatOS da classe
        self.__id_pessoa: int = id_pessoa
        self.__nome: str = nome
        self.__morada: str = morada
        self.__telefone: str = telefone

        # Utilização do setter para validar a data de nascimento
        # e calcular automaticamente a idade
        self.set_data_nasc(data_nasc)

        # Utilização do setter para validar a idade antes de a atribuir
        self.set_idade(idade)

        self.__nro_BI: str = nro_BI
        self.__email: str = email

    # Métodos Get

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

    # Métodos Set
    # Aplicando as respectivas validações antes da atribuição

    def set_id_pessoa(self, id_pessoa: int) -> None:
        # Verifica se o ID é maior que 0
        if id_pessoa <= 0:
            raise ValueError("O ID inválido")
        self.__id_pessoa = id_pessoa

    def set_nome(self, nome: str) -> None:
        # Verifica se o nome não está vazio
        if not nome.strip():
            raise ValueError("O nome não pode estar vazio.")
        self.__nome = nome

    def set_morada(self, morada: str) -> None:
        # Verifica se a morada não está vazia
        if not morada.strip():
            raise ValueError("A morada não pode estar vazia.")
        self.__morada = morada

    def set_telefone(self, telefone: str) -> None:
        # Verifica se o telefone não está vazio
        if not telefone.strip():
            raise ValueError("O telefone não pode estar vazio.")
        self.__telefone = telefone

    def set_data_nasc(self, data_nasc: date) -> None:
        # Verifica se o valor recebido é do tipo date
        if type(data_nasc) is not date:
            raise TypeError("A data de nascimento deve ser do tipo date.")

        # Impede a atribuição de uma data de nascimento futura
        if data_nasc > date.today():
            raise ValueError("A data de nascimento não pode ser futura.")

        self.__data_nasc: date = data_nasc

        # Actualiza a idade de acordo com a nova data de nascimento
        hoje: date = date.today()
        idade_calculada: int = hoje.year - data_nasc.year

        if (hoje.month, hoje.day) < (data_nasc.month, data_nasc.day):
            idade_calculada -= 1

        self.__idade: int = idade_calculada

    def set_idade(self, idade: int) -> None:
        # Verifica se a idade é negativa
        if idade < 0:
            raise ValueError("A idade não pode ser negativa.")

        # Usa a data actual e calcula a idade com base no ano de nascimento
        hoje: date = date.today()
        idade_calculada: int = hoje.year - self.__data_nasc.year

        # Verifica se a pessoa ainda não fez anos no ano actual
        if (hoje.month, hoje.day) < (self.__data_nasc.month, self.__data_nasc.day):
            idade_calculada -= 1

        # Compara a idade recebida com a idade calculada
        if idade != idade_calculada:
            raise ValueError("A idade não corresponde à data de nascimento.")

        self.__idade: int = idade

    def set_nro_BI(self, nro_BI: str) -> None:
        # Verifica se o número do BI não está vazio
        if not nro_BI.strip():
            raise ValueError("O número do BI não pode estar vazio.")
        self.__nro_BI = nro_BI

    def set_email(self, email: str) -> None:
        # Verifica se o email contém @ e um ponto no domínio
        if "@" not in email or "." not in email.split("@")[-1]:
            raise ValueError("Introduza um endereço de email válido.")
        self.__email = email

    # MÉTODOS OPERACIONAIS

    # Devolve uma mensagem de confirmação do cadastro da pessoa
    def cadastrar_pessoa(self) -> str:
        return f"Pessoa {self.__nome} cadastrada com sucesso."

    # Devolve todos os dados da pessoa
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

    # Permite actualizar os dados da pessoa.
    # Apenas os parâmetros recebidos são alterados, os que permanecem com o valor None não sofrem alterações
    def editarDados(self, nome: str | None = None, morada: str | None = None,
                    telefone: str | None = None, data_nasc: date | None = None,
                    nro_BI: str | None = None, email: str | None = None) -> str:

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

    # Devolve uma mensagem a indicar a eliminação da pessoa
    def Eliminar_pessoa(self) -> str:
        return f"Pessoa {self.__nome} eliminada."

    # MÉTODO ESPECIAL
    # Permite representar o objecto como texto, usando os dados devolvidos pelo método consultarDados()
    def __str__(self) -> str:
        return self.consultarDados()
