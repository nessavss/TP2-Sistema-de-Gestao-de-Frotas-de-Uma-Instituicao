from typing import Optional
from datetime import date


class Autocarro:
    def __init__(self,id_autocarro: int,numero_matricula: str,marca: str,modelo: str,cor: str,lotacao: int,kilometragem: float,ano_fabrico: int,estado: str) -> None:
        self.__id_autocarro = id_autocarro
        self.__numero_matricula = numero_matricula
        self.__marca = marca
        self.__modelo = modelo
        self.__cor = cor
        self.__lotacao = lotacao
        self.__kilometragem = kilometragem
        self.__ano_fabrico = ano_fabrico
        self.__estado = estado

    def get_id_autocarro(self) -> int:
        return self.__id_autocarro

    def set_id_autocarro(self, id_autocarro: int) -> None:
        if id_autocarro <= 0:
            raise ValueError("ID inválido.")
        self.__id_autocarro = id_autocarro

    def get_numero_matricula(self) -> str:
        return self.__numero_matricula

    def set_numero_matricula(self, valor: str) -> None:
        if not valor.strip():
            raise ValueError("Matrícula vazia.")
        self.__numero_matricula = valor

    def get_marca(self) -> str:
        return self.__marca

    def set_marca(self, valor: str) -> None:
        if not valor.strip():
            raise ValueError("Marca vazia.")
        self.__marca = valor

    def get_modelo(self) -> str:
        return self.__modelo

    def set_modelo(self, valor: str) -> None:
        if not valor.strip():
            raise ValueError("Modelo vazio.")
        self.__modelo = valor

    def get_cor(self) -> str:
        return self.__cor

    def set_cor(self, valor: str) -> None:
        if not valor.strip():
            raise ValueError("Cor vazia.")
        self.__cor = valor

    def get_lotacao(self) -> int:
        return self.__lotacao

    def set_lotacao(self, valor: int) -> None:
        if valor <= 0:
            raise ValueError("Lotação deve ser positiva.")
        self.__lotacao = valor

    def get_kilometragem(self) -> float:
        return self.__kilometragem

    def set_kilometragem(self, valor: float) -> None:
        if valor < 0:
            raise ValueError("Kilometragem não pode ser negativa.")
        self.__kilometragem = valor

    def get_ano_fabrico(self) -> int:
        return self.__ano_fabrico

    def set_ano_fabrico(self, valor: int) -> None:
        if valor < date.today().year - 30:
            raise ValueError("Autocarro demasiado antigo.")
        if valor > date.today().year:
            raise ValueError("O ano de fabrico inválido.")
        self.__ano_fabrico = valor

    def get_estado(self) -> str:
        return self.__estado

    def set_estado(self, valor: str) -> None:
        if not valor.strip():
            raise ValueError("Estado vazio.")
        self.__estado = valor

    def cadastrar_autocarro(self) -> None:
        print(f"Autocarro {self.__numero_matricula} cadastrado.")

    def consultar_autocarro(self) -> str:
        return (
            f"ID: {self.__id_autocarro} | Matrícula: {self.__numero_matricula} | "
            f"Marca: {self.__marca} | Modelo: {self.__modelo} | Cor: {self.__cor} | "
            f"Lotação: {self.__lotacao} | Kilometragem: {self.__kilometragem} km | Ano: {self.__ano_fabrico} | Estado: {self.__estado}"
        )

    def editar_autocarro(self,cor: Optional[str] = None,lotacao: Optional[int] = None,estado: Optional[str] = None) -> None:
        if cor is not None:
            self.set_cor(cor)
        if lotacao is not None:
            self.set_lotacao(lotacao)
        if estado is not None:
            self.set_estado(estado)

    def eliminar_autocarro(self) -> None:
        print(f"Autocarro {self.__numero_matricula} eliminado.")

    def atualizar_quilometragem(self, km: float) -> None:
        if km < self.__kilometragem:
            raise ValueError("A nova Kilometragem não pode ser inferior à anterior.")

        self.set_kilometragem(km)
        print(f"Quilometragem do autocarro {self.__numero_matricula} atualizada para {km} km.")

    def __str__(self) -> str:
        return self.consultar_autocarro()