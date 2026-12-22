
from datetime import date


class Autocarro:

    # MÉTODO CONSTRUTOR
    def __init__(
        self,
        id_autocarro: int,
        numero_matricula: str,
        marca: str,
        modelo: str,
        cor: str,
        lotacao: int,
        kilometragem: float,
        ano_fabrico: int,
        estado: str
    ) -> None:

        # Inicialização dos atributos privados
        self.__id_autocarro: int = id_autocarro
        self.__numero_matricula: str = numero_matricula
        self.__marca: str = marca
        self.__modelo: str = modelo
        self.__cor: str = cor
        self.__lotacao: int = lotacao
        self.__kilometragem: float = kilometragem
        self.__ano_fabrico: int = ano_fabrico
        self.__estado: str = estado

    # MÉTODOS GETTERS

    def get_id_autocarro(self) -> int:
        return self.__id_autocarro

    def get_numero_matricula(self) -> str:
        return self.__numero_matricula

    def get_marca(self) -> str:
        return self.__marca

    def get_modelo(self) -> str:
        return self.__modelo

    def get_cor(self) -> str:
        return self.__cor

    def get_lotacao(self) -> int:
        return self.__lotacao

    def get_kilometragem(self) -> float:
        return self.__kilometragem

    def get_ano_fabrico(self) -> int:
        return self.__ano_fabrico

    def get_estado(self) -> str:
        return self.__estado

    # MÉTODOS SETTERS

    def set_id_autocarro(self, valor: int) -> None:
        # Verifica se o ID é um número inteiro positivo
        if not isinstance(valor, int) or isinstance(valor, bool):
            raise TypeError("O ID deve ser um número inteiro.")

        if valor <= 0:
            raise ValueError("ID inválido.")

        self.__id_autocarro: int = valor

    def set_numero_matricula(self, valor: str) -> None:
        # Verifica se a matrícula é uma string não vazia
        if not isinstance(valor, str):
            raise TypeError("A matrícula deve ser uma string.")

        if not valor.strip():
            raise ValueError("Matrícula vazia.")

        self.__numero_matricula: str = valor.strip()

    def set_marca(self, valor: str) -> None:
        # Verifica se a marca é uma string não vazia
        if not isinstance(valor, str):
            raise TypeError("A marca deve ser uma string.")

        if not valor.strip():
            raise ValueError("Marca vazia.")

        self.__marca: str = valor.strip()

    def set_modelo(self, valor: str) -> None:
        # Verifica se o modelo é uma string não vazia
        if not isinstance(valor, str):
            raise TypeError("O modelo deve ser uma string.")

        if not valor.strip():
            raise ValueError("Modelo vazio.")

        self.__modelo: str = valor.strip()

    def set_cor(self, valor: str) -> None:
        # Verifica se a cor é uma string não vazia
        if not isinstance(valor, str):
            raise TypeError("A cor deve ser uma string.")

        if not valor.strip():
            raise ValueError("Cor vazia.")

        self.__cor: str = valor.strip()

    def set_lotacao(self, valor: int) -> None:
        # Verifica se a lotação é um número inteiro positivo
        if not isinstance(valor, int) or isinstance(valor, bool):
            raise TypeError("A lotação deve ser um número inteiro.")

        if valor <= 0:
            raise ValueError("Lotação deve ser positiva.")

        self.__lotacao: int = valor

    def set_kilometragem(self, valor: float) -> None:
        # Verifica se a quilometragem é numérica e não negativa
        if not isinstance(valor, (int, float)) or isinstance(valor, bool):
            raise TypeError("A quilometragem deve ser numérica.")

        if valor < 0:
            raise ValueError("Kilometragem não pode ser negativa.")

        self.__kilometragem: float = float(valor)

    def set_ano_fabrico(self, valor: int) -> None:
        # Verifica se o ano de fabrico é um número inteiro
        if not isinstance(valor, int) or isinstance(valor, bool):
            raise TypeError("O ano de fabrico deve ser um número inteiro.")

        # Impede anos inválidos ou posteriores ao ano actual
        if valor <= 0 or valor > date.today().year:
            raise ValueError("Ano de fabrico inválido.")

        self.__ano_fabrico: int = valor

    def set_estado(self, valor: str) -> None:
        # Verifica se o estado é uma string não vazia
        if not isinstance(valor, str):
            raise TypeError("O estado deve ser uma string.")

        if not valor.strip():
            raise ValueError("Estado vazio.")

        self.__estado: str = valor.strip()

    # MÉTODO DE CADASTRO
    # Devolve uma mensagem de confirmação do cadastro do autocarro

    def cadastrar_autocarro(self) -> str:
        return f"Autocarro {self.__numero_matricula} cadastrado."

    # MÉTODO DE CONSULTA
    # Devolve todos os dados do autocarro

    def consultar_autocarro(self) -> str:
        return (
            f"ID: {self.__id_autocarro} | Matrícula: {self.__numero_matricula} | "
            f"Marca: {self.__marca} | Modelo: {self.__modelo} | Cor: {self.__cor} | "
            f"Lotação: {self.__lotacao} | Kilometragem: {self.__kilometragem} km | "
            f"Ano: {self.__ano_fabrico} | Estado: {self.__estado}"
        )

    # MÉTODO DE EDIÇÃO
    # Permite alterar a cor, a lotação e o estado do autocarro

    def editar_autocarro(
            self,
            id_autocarro: int | None = None,
            numero_matricula: str | None = None,
            marca: str | None = None,
            modelo: str | None = None,
            cor: str | None = None,
            lotacao: int | None = None,
            kilometragem: float | None = None,
            ano_fabrico: int | None = None,
            estado: str | None = None
    ) -> str:

        if id_autocarro is not None:
            self.set_id_autocarro(id_autocarro)

        if numero_matricula is not None:
            self.set_numero_matricula(numero_matricula)

        if marca is not None:
            self.set_marca(marca)

        if modelo is not None:
            self.set_modelo(modelo)

        if cor is not None:
            self.set_cor(cor)

        if lotacao is not None:
            self.set_lotacao(lotacao)

        if kilometragem is not None:
            self.set_kilometragem(kilometragem)

        if ano_fabrico is not None:
            self.set_ano_fabrico(ano_fabrico)

        if estado is not None:
            self.set_estado(estado)

        return "Dados do autocarro actualizados com sucesso."

    # Devolve uma mensagem referente a eliminação do autocarro

    def eliminar_autocarro(self) -> str:
        return f"Autocarro {self.__numero_matricula} eliminado."

    # MÉTODO DE ACTUALIZAÇÃO DA QUILOMETRAGEM

    def atualizar_quilometragem(self, km: float) -> str:

        # Verifica se o novo valor é numérico
        if not isinstance(km, (int, float)) or isinstance(km, bool):
            raise TypeError("A quilometragem deve ser numérica.")

        # Impede que a quilometragem seja inferior à anterior
        if km < self.__kilometragem:
            raise ValueError("A nova kilometragem não pode ser inferior à anterior.")

        self.set_kilometragem(km)

        return (
            f"Quilometragem do autocarro {self.__numero_matricula} "
            f"actualizada para {km} km."
        )

    # Devolve uma representação textual dos dados do autocarro

    def __str__(self) -> str:
        return self.consultar_autocarro()
