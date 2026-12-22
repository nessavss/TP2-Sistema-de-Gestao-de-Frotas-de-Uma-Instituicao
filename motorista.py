from datetime import date
from func import Funcionario


class Motorista(Funcionario):

    # CONSTRUTOR
    def __init__(
            self,
            id_pessoa: int, nome: str, morada: str,
            telefone: str, data_nasc: date, idade: int,
            nro_BI: str, email: str,
            id_funcionario: int, cargo: str,
            data_admissao: date, departamento: str,
            salario: float, turno: str,
            id_motorista: int, numero_carta: str,
            categoria_carta: str, validade_carta: date,
            anos_experiencia: int, estado_motorista: str,
            data_emissao_carta: date):

        # Inicialização dos atributos herdados da classe Funcionario
        super().__init__(
            id_pessoa, nome, morada, telefone, data_nasc, idade,
            nro_BI, email, id_funcionario, cargo, data_admissao,
            departamento, salario, turno
        )

        # Inicialização dos atributos próprios da classe Motorista
        self.__id_motorista: int = id_motorista
        self.__numero_carta: str = numero_carta
        self.__categoria_carta: str = categoria_carta
        self.__validade_carta: date = validade_carta
        self.__anos_experiencia: int = anos_experiencia
        self.__estado_motorista: str = estado_motorista
        self.__data_emissao_carta: date = data_emissao_carta

        # Validação das datas durante a criação do objecto
        self.set_data_emissao_carta(data_emissao_carta)
        self.set_validade_carta(validade_carta)

    # MÉTODOS GETTERS
    def get_id_motorista(self) -> int:
        return self.__id_motorista

    def get_numero_carta(self) -> str:
        return self.__numero_carta

    def get_categoria_carta(self) -> str:
        return self.__categoria_carta

    def get_validade_carta(self) -> date:
        return self.__validade_carta

    def get_anos_experiencia(self) -> int:
        return self.__anos_experiencia

    def get_estado_motorista(self) -> str:
        return self.__estado_motorista

    def get_data_emissao_carta(self) -> date:
        return self.__data_emissao_carta

    # MÉTODOS SETTERS aplicando as respectivas validações

    def set_id_motorista(self, id_motorista: int) -> None:
        #verifica se o ID é maior que 0
        if id_motorista <= 0:
            raise ValueError("ID inválido.")
        self.__id_motorista = id_motorista

    def set_numero_carta(self, numero_carta: str) -> None:
        # verifica se o número da carta não está vazio
        if not numero_carta.strip():
            raise ValueError("Número da carta vazio.")
        self.__numero_carta = numero_carta

    def set_categoria_carta(self, categoria_carta: str) -> None:
        #verifica se a categoria não está vazia
        if not categoria_carta.strip():
            raise ValueError("Categoria vazia.")
        self.__categoria_carta = categoria_carta

    def set_validade_carta(self, validade_carta: date) -> None:
        # Verifica se a data de validade foi fornecida no tipo de dado correcto
        if not isinstance(validade_carta, date):
            raise TypeError("A validade da carta deve ser uma data no formato DD/MM/AAAA.")

        self.__validade_carta = validade_carta

    def set_anos_experiencia(self, anos_experiencia: int) -> None:
        # verifica se os anos de experiência são negativos
        if anos_experiencia < 0:
            raise ValueError("Inválido. Anos de experiência negativos.")
        self.__anos_experiencia = anos_experiencia

    def set_estado_motorista(self, estado_motorista: str) -> None:
        #verifica se o estado do motorista não está vazio
        if not estado_motorista.strip():
            raise ValueError("Estado vazio.")
        self.__estado_motorista = estado_motorista

    def set_data_emissao_carta(self, data_emissao_carta: date) -> None:
        # Verifica se a data de emissão corresponde ao tipo date
        if not isinstance(data_emissao_carta, date):
            raise TypeError("A data de emissão deve ser uma data no formato DD/MM/AAAA.")

        # Impede que a data de emissão seja posterior à data actual
        if data_emissao_carta > date.today():
            raise ValueError("A data de emissão da carta não pode ser futura.")

        self.__data_emissao_carta = data_emissao_carta

    # MÉTODO DE CADASTRO Devolve uma mensagem de confirmação do cadastro do motorista

    def cadastrar_motorista(self) -> str:
        return f"Motorista {self.__numero_carta} cadastrado."

    # MÉTODO DE CONSULTA
    # Devolve os dados herdados do funcionário e os dados próprios do motorista

    def consultar_motorista(self) -> str:
        return (
            f"{super().Consultar_funcionario()}\n"
            f"ID do Motorista: {self.__id_motorista}\n"
            f"Número da carta: {self.__numero_carta}\n"
            f"Categoria: {self.__categoria_carta}\n"
            f"Validade: {self.__validade_carta}\n"
            f"Anos de experiência: {self.__anos_experiencia}\n"
            f"Estado: {self.__estado_motorista}\n"
            f"Data de emissão: {self.__data_emissao_carta}"
        )

    # MÉTODO DE EDIÇÃO
    # Permite editar os dados herdados e os atributos próprios do motorista

    def editar_motorista(
            self, nome: str | None = None, morada: str | None = None,
            telefone: str | None = None, data_nasc: date | None = None,
            nro_BI: str | None = None, email: str | None = None,
            cargo: str | None = None, data_admissao: date | None = None,
            departamento: str | None = None, salario: float | None = None,
            turno: str | None = None, numero_carta: str | None = None,
            categoria_carta: str | None = None,
            validade_carta: date | None = None,
            anos_experiencia: int | None = None,
            estado_motorista: str | None = None,
            data_emissao_carta: date | None = None) -> None:

        # Chama o método da classe Funcionario para editar os atributos herdados
        super().Editar_Funcionario(
            nome, morada, telefone, data_nasc, nro_BI, email,
            cargo, data_admissao, departamento, salario, turno
        )

        # Altera o número da carta, caso tenha sido fornecido
        if numero_carta is not None:
            self.set_numero_carta(numero_carta)

        # Altera a categoria da carta, caso tenha sido fornecida
        if categoria_carta is not None:
            self.set_categoria_carta(categoria_carta)

        # Altera a validade da carta, caso tenha sido fornecida
        if validade_carta is not None:
            self.set_validade_carta(validade_carta)

        # Altera os anos de experiência, caso tenham sido fornecidos
        if anos_experiencia is not None:
            self.set_anos_experiencia(anos_experiencia)

        # Altera o estado do motorista, caso tenha sido fornecido
        if estado_motorista is not None:
            self.set_estado_motorista(estado_motorista)

        # Altera a data de emissão da carta, caso tenha sido fornecida
        if data_emissao_carta is not None:
            self.set_data_emissao_carta(data_emissao_carta)

    # MÉTODO DE VERIFICAÇÃO DA VALIDADE DA CARTA
    # Verifica se a carta ainda está dentro do prazo de validade

    def verificar_validade_carta(self) -> bool:
        valida = self.__validade_carta >= date.today()
        return valida

    # MÉTODO DE ELIMINAÇÃO, Devolve uma mensagem de confirmação da eliminação do motorista

    def eliminar_motorista(self) -> str:
        return f"Motorista {self.__id_motorista} eliminado."

    # MÉTODO ESPECIAL, Devolve uma representação textual dos dados do motorista

    def __str__(self) -> str:
        return self.consultar_motorista()
