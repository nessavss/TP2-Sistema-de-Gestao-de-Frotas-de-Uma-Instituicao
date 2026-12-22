
from datetime import date
from pessoa import Pessoa


class Estudante(Pessoa):

    # Método construtor
    def __init__(self, id_pessoa: int, nome: str, morada: str, telefone: str,
                 data_nasc: date, idade: int, nro_BI: str, email: str,
                 id_estudante: int, nro_matricula: int, ano_escolar: int,
                 turno: str, curso: str):

        # Inicialização dos atributos herdados da classe Pessoa através do super
        super().__init__(id_pessoa, nome, morada, telefone, data_nasc,
                         idade, nro_BI, email)

        # Inicialização dos atributos privados próprios da classe Estudante
        self.__id_estudante: int = id_estudante
        self.__nro_matricula: int = nro_matricula
        self.__ano_escolar: int = ano_escolar
        self.__turno: str = turno
        self.__curso: str = curso

    # métodos get da classe estudante

    def get_id_estudante(self) -> int:
        return self.__id_estudante

    def get_nro_matricula(self) -> int:
        return self.__nro_matricula

    def get_ano_escolar(self) -> int:
        return self.__ano_escolar

    def get_turno(self) -> str:
        return self.__turno

    def get_curso(self) -> str:
        return self.__curso

    # MÉTODOS SET aplicando as respectivas validações

    def set_id_estudante(self, id_estudante: int) -> None:
        # Verifica se o ID do estudante é maior que 0
        if id_estudante <= 0:
            raise ValueError("ID de estudante inválido..")
        self.__id_estudante = id_estudante

    def set_nro_matricula(self, nro_matricula: int) -> None:
        # Verifica se o número de matrícula é positivo
        if nro_matricula <= 0:
            raise ValueError("Número de matrícula inválido.")
        self.__nro_matricula = nro_matricula

    def set_ano_escolar(self, ano_escolar: int) -> None:
        # Verifica se o ano escolar é maior que 0
        if ano_escolar <= 0:
            raise ValueError("Ano escolar inválido.")
        self.__ano_escolar = ano_escolar

    def set_turno(self, turno: str) -> None:
        # Verifica se o turno não está vazio
        if not turno.strip():
            raise ValueError("O turno não pode estar vazio.")
        self.__turno = turno

    def set_curso(self, curso: str) -> None:
        # Verifica se o curso não está vazio
        if not curso.strip():
            raise ValueError("O curso não pode estar vazio.")
        self.__curso = curso

    # MÉTODOS OPERACIONAIS

    # Devolve uma mensagem de confirmação do cadastro do estudante usando o nome herdado da classe Pessoa
    def Cadastrar_estudante(self) -> str:
        return (
            f"Estudante {self.get_nome()} "
            f"cadastrado com sucesso."
        )

    # Permite actualizar os dados do estudante através dos parâmetros que recebem novos valores
    def Editar_estudante(self, nome: str | None = None, morada: str | None = None,
                         telefone: str | None = None, data_nasc: date | None = None,
                         nro_BI: str | None = None, email: str | None = None,
                         nro_matricula: int | None = None,
                         ano_escolar: int | None = None,
                         turno: str | None = None,
                         curso: str | None = None) -> str:

        # Chama o método de edição da classe Pessoa para actualizar os atributos herdados
        super().editarDados(nome, morada, telefone, data_nasc, nro_BI, email)

        #Apenas os parâmetros recebidos são alterados, os que permanecem com o valor None não sofrem alterações

        if nro_matricula is not None:
            self.set_nro_matricula(nro_matricula)

        if ano_escolar is not None:
            self.set_ano_escolar(ano_escolar)

        if turno is not None:
            self.set_turno(turno)

        if curso is not None:
            self.set_curso(curso)

        # Devolve uma mensagem de confirmação da actualização dos dados
        return "Dados do estudante actualizados com sucesso."

    # Devolve todos os dados do estudante incluindo os atributos herdados da classe Pessoa e os seus próprios
    def Consultar_estudante(self) -> str:
        return (
            f"{super().consultarDados()}\n"
            f"ID do Estudante: {self.__id_estudante}\n"
            f"Número de matrícula: {self.__nro_matricula}\n"
            f"Ano escolar: {self.__ano_escolar}\n"
            f"Turno: {self.__turno}\n"
            f"Curso: {self.__curso}"
        )

    # Devolve uma mensagem a indicar a eliminação do estudante
    def Eliminar_estudante(self) -> str:
        return (
            f"Estudante {self.get_nome()} eliminado."
        )

    # MÉTODO ESPECIAL
    # utilizando os dados devolvidos pelo método Consultar_estudante()
    def __str__(self) -> str:
        return self.Consultar_estudante()

