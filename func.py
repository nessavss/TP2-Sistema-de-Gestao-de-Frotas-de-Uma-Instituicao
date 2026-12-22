
from datetime import date
from pessoa import Pessoa


class Funcionario(Pessoa):

    # MÉTODO CONSTRUTOR
    def __init__(self, id_pessoa: int, nome: str, morada: str, telefone: str, data_nasc: date, idade: int, nro_BI: str, email: str, id_funcionario: int, cargo: str, data_admissao: date ,departamento: str ,salario: float
                 ,turno: str):

        # Inicialização dos atributos herdados da classe Pessoa através do super
        super().__init__(id_pessoa ,nome ,morada ,telefone ,data_nasc ,idade ,nro_BI ,email)

        # Inicialização dos atributos privados próprios da classe Funcionario
        self.__id_funcionario = id_funcionario
        self.__cargo = cargo
        self.__data_admissao = data_admissao
        self.__departamento = departamento
        self.__salario = salario
        self.__turno = turno

    # MÉTODOS GET

    def get_id_funcionario(self) -> int:
        return self.__id_funcionario

    def get_cargo(self) -> str:
        return self.__cargo

    def get_data_admissao(self) -> date:
        return self.__data_admissao

    def get_departamento(self) -> str:
        return self.__departamento

    def get_salario(self) -> float:
        return self.__salario

    def get_turno(self) -> str:
        return self.__turno

    # MÉTODOS SET
    def set_id_funcionario(self, id_funcionario: int) -> None:
        # Verifica se o ID do funcionário é maior que 0
        if id_funcionario <= 0:
            raise ValueError("ID do funcionário inválido.")
        self.__id_funcionario = id_funcionario

    def set_cargo(self, cargo: str) -> None:
        # Verifica se o cargo não está vazio
        if not cargo.strip():
            raise ValueError("O cargo não pode estar vazio.")
        self.__cargo = cargo

    def set_data_admissao(self, data_admissao: date) -> None:
        # Verifica se o valor recebido é do tipo date
        if not isinstance(data_admissao, date):
            raise TypeError("A data de admissão deve ser do tipo date.")

        # Impede a atribuição de uma data de admissão futura
        if data_admissao > date.today():
            raise ValueError("A data de admissão não pode ser futura.")
        self.__data_admissao = data_admissao

    def set_departamento(self, departamento: str) -> None:
        # Verifica se o departamento não está vazio
        if not departamento.strip():
            raise ValueError("O departamento não pode estar vazio.")
        self.__departamento = departamento

    def set_salario(self, salario: float) -> None:
        # Verifica se o salário não é negativo
        if salario < 0:
            raise ValueError("O salário não pode ser negativo.")
        self.__salario = salario

    def set_turno(self, turno: str) -> None:
        # Verifica se o turno não está vazio
        if not turno.strip():
            raise ValueError("O turno não pode estar vazio.")
        self.__turno = turno

    # MÉTODOS OPERACIONAIS

    # Devolve uma mensagem de confirmação do cadastro usando o nome herdado da classe Pessoa
    def Cadastrar_funcionario(self) -> str:
        return (
            f"Funcionário {self.get_nome()} "
            f"cadastrado com sucesso."
        )

    # Permite actualizar os dados do funcionário através dos parâmetros que recebem novos valores
    def Editar_Funcionario(self ,nome: str | None = None ,morada: str | None = None ,telefone: str | None = None,
                           data_nasc: date | None = None ,nro_BI: str | None = None ,email: str | None = None
                           ,cargo: str | None = None,
                           data_admissao: date | None = None ,departamento: str | None = None,
                           salario: float | None = None ,turno: str | None = None) -> str:

        # Chama o método de edição da classe Pessoa para actualizar os atributos herdados
        super().editarDados(nome, morada, telefone, data_nasc, nro_BI, email)

        if cargo is not None:
            self.set_cargo(cargo)

        if data_admissao is not None:
            self.set_data_admissao(data_admissao)

        if departamento is not None:
            self.set_departamento(departamento)

        if salario is not None:
            self.set_salario(salario)

        if turno is not None:
            self.set_turno(turno)

        # Devolve uma mensagem de confirmação da actualização dos dados
        return "Dados do funcionário actualizados com sucesso."

    # Devolve todos os dados do funcionário, incluindo os atributos herdados da classe Pessoa
    def Consultar_funcionario(self) -> str:
        return (
            f"{super().consultarDados()}\n"
            f"ID do Funcionário: {self.__id_funcionario}\n"
            f"Cargo: {self.__cargo}\n"
            f"Data de admissão: {self.__data_admissao}\n"
            f"Departamento: {self.__departamento}\n"
            f"Salário: {self.__salario:.2f}\n"
            f"Turno: {self.__turno}"
        )

    # Devolve uma mensagem a indicar a eliminação do funcionário
    def Eliminar_funcionario(self) -> str:
        return (
            f"Funcionário {self.get_nome()} eliminado"
        )

    # MÉTODO ESPECIAL

    # Permite representar o objecto como texto,
    # utilizando os dados devolvidos pelo método Consultar_funcionario()
    def __str__(self) -> str:
        return self.Consultar_funcionario()

