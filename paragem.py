from typing import Optional

class Paragem:
    def __init__(self, id_paragem: int, localizacao: str, nome: str, ponto_referencia: str, ordem_paragem: int) -> None:
        self.__id_paragem = id_paragem
        self.__localizacao = localizacao
        self.__nome = nome
        self.__ponto_referencia = ponto_referencia
        self.__ordem_paragem = ordem_paragem

    def get_id_paragem(self) -> int: return self.__id_paragem
    def set_id_paragem(self, valor: int) -> None:
        if valor <= 0: raise ValueError("ID inválido.")
        self.__id_paragem = valor

    def get_localizacao(self) -> str: return self.__localizacao
    def set_localizacao(self, valor: str) -> None:
        if not valor.strip(): raise ValueError("Localização vazia.")
        self.__localizacao = valor

    def get_nome(self) -> str: return self.__nome
    def set_nome(self, valor: str) -> None:
        if not valor.strip(): raise ValueError("Nome vazio.")
        self.__nome = valor

    def get_ponto_referencia(self) -> str: return self.__ponto_referencia
    def set_ponto_referencia(self, valor: str) -> None:
        if not valor.strip(): raise ValueError("Ponto de referência vazio.")
        self.__ponto_referencia = valor

    def get_ordem_paragem(self) -> int: return self.__ordem_paragem
    def set_ordem_paragem(self, valor: int) -> None:
        if valor <= 0: raise ValueError("Ordem inválida.")
        self.__ordem_paragem = valor

    def cadastrar_paragem(self) -> None:
        print(f"Paragem {self.__nome} cadastrada.")

    def consultar_paragem(self) -> str:
        return (
            f"ID: {self._id_paragem} | Localização: {self.localizacao} | Nome: {self._nome} | "
            f"Ponto de referência: {self._ponto_referencia} | Ordem: {self._ordem_paragem}"
        )

    def editar_paragem(
        self,
        localizacao: Optional[str] = None,
        nome: Optional[str] = None,
        ponto_referencia: Optional[str] = None,
        ordem_paragem: Optional[int] = None,
    ) -> None:
        if localizacao is not None: self.set_localizacao(localizacao)
        if nome is not None: self.set_nome(nome)
        if ponto_referencia is not None: self.set_ponto_referencia(ponto_referencia)
        if ordem_paragem is not None: self.set_ordem_paragem(ordem_paragem)

    def eliminar_paragem(self) -> None:
        print(f"Paragem {self.__nome} eliminada.")

    def __str__(self) -> str:
        return self.consultar_paragem()