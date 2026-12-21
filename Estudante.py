
from datetime import date
from pessoa import Pessoa


class Estudante(Pessoa):

    # CONSTRUTOR
    def __init__(self, id_pessoa: int, nome: str, morada: str, telefone: str, data_nasc: date, idade: int, nro_BI: str, email: str, id_estudante: int, nro_matricula: int, ano_escolar: int, turno: str, curso: str):

        # Inicialização dos atributos herdados
        super().__init__(id_pessoa,nome,morada,telefone,data_nasc,idade,nro_BI,email)

        # Inicialização dos atributos próprios
        self.__id_estudante = id_estudante
        self.__nro_matricula = nro_matricula
        self.__ano_escolar = ano_escolar
        self.__turno = turno
        self.__curso = curso

    # GETTERS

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

    # SETTERS

    def set_id_estudante(self, id_estudante: int) -> None:
        if id_estudante <= 0:
            raise ValueError("O ID do estudante deve ser positivo.")
        self.__id_estudante = id_estudante

    def set_nro_matricula(self, nro_matricula: int) -> None:
        if nro_matricula <= 0:
            raise ValueError("O número de matrícula deve ser positivo.")
        self.__nro_matricula = nro_matricula

    def set_ano_escolar(self, ano_escolar: int) -> None:
        if ano_escolar <= 0:
            raise ValueError("O ano escolar deve ser positivo.")
        self.__ano_escolar = ano_escolar

    def set_turno(self, turno: str) -> None:
        if not turno.strip():
            raise ValueError("O turno não pode estar vazio.")
        self.__turno = turno

    def set_curso(self, curso: str) -> None:
        if not curso.strip():
            raise ValueError("O curso não pode estar vazio.")
        self.__curso = curso

    # MÉTODOS OPERACIONAIS

    def Cadastrar_estudante(self) -> str:
        return (
            f"Estudante {self.get_nome()} "
            f"cadastrado com sucesso."
        )

    def Editar_estudante(self,nome: str | None = None,morada: str | None = None,telefone: str | None = None,
                         data_nasc: date | None = None,nro_BI: str | None = None,email: str | None = None,
                         nro_matricula: int | None = None,ano_escolar: int | None = None,turno: str | None = None,
                         curso: str | None = None) -> str:

        super().editarDados( nome, morada, telefone, data_nasc, nro_BI, email)

        if nro_matricula is not None:
            self.set_nro_matricula(nro_matricula)

        if ano_escolar is not None:
            self.set_ano_escolar(ano_escolar)

        if turno is not None:
            self.set_turno(turno)

        if curso is not None:
            self.set_curso(curso)

        return "Dados do estudante actualizados com sucesso."

    def Consultar_estudante(self) -> str:
        return (
            f"{super().consultarDados()}\n"
            f"ID do Estudante: {self.__id_estudante}\n"
            f"Número de matrícula: {self.__nro_matricula}\n"
            f"Ano escolar: {self.__ano_escolar}\n"
            f"Turno: {self.__turno}\n"
            f"Curso: {self.__curso}"
        )

    def Eliminar_estudante(self) -> str:
        return (
            f"Pedido de eliminação do estudante "
            f"{self.get_nome()}."
        )

    # MÉTODO ESPECIAL

    def __str__(self) -> str:
        return self.Consultar_estudante()
