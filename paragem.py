from typing import Optional


class Paragem:
    def __init__(self, id_paragem: int, localizacao: str, nome: str, ponto_referencia: str, ordem_paragem: int) -> None:
        self.__id_paragem: int = id_paragem
        self.__localizacao: str = localizacao
        self.__nome: str = nome
        self.__ponto_referencia: str = ponto_referencia
        self.__ordem_paragem: int = ordem_paragem

    def get_id_paragem(self) -> int: return self.__id_paragem

    def set_id_paragem(self, valor: int) -> None:
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValueError("ID inválido.")
        self.__id_paragem = valor

    def get_localizacao(self) -> str: return self.__localizacao

    def set_localizacao(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("Localização inválida.")
        self.__localizacao = valor

    def get_nome(self) -> str: return self.__nome

    def set_nome(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("Nome inválido.")
        self.__nome = valor

    def get_ponto_referencia(self) -> str:
        return self.__ponto_referencia

    def set_ponto_referencia(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("Ponto de referência inválido.")
        self.__ponto_referencia = valor

    def get_ordem_paragem(self) -> int: return self.__ordem_paragem

    def set_ordem_paragem(self, valor: int) -> None:
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValueError("Ordem inválida.")
        self.__ordem_paragem = valor

    def cadastrar_paragem(self) -> None:
        print(f"Paragem {self.__nome} cadastrada.")

    def consultar_paragem(self) -> str:
        return (
            f"ID: {self.__id_paragem} | Localização: {self.__localizacao} | Nome: {self.__nome} | "
            f"Ponto de referência: {self.__ponto_referencia} | Ordem: {self.__ordem_paragem}"
        )

    def editar_paragem(
        self,
        localizacao: Optional[str] = None,
        nome: Optional[str] = None,
        ponto_referencia: Optional[str] = None,
        ordem_paragem: Optional[int] = None,
    ) -> None:
        if localizacao is not None:
            self.set_localizacao(localizacao)
        if nome is not None:
            self.set_nome(nome)
        if ponto_referencia is not None:
            self.set_ponto_referencia(ponto_referencia)
        if ordem_paragem is not None:
            self.set_ordem_paragem(ordem_paragem)

    def eliminar_paragem(self) -> None:
        print(f"Paragem {self.__nome} eliminada.")

    def __str__(self) -> str:
        return self.consultar_paragem()
