from pessoa import Pessoa
from Estudante import Estudante
from func import Funcionario
from motorista import Motorista
from Instituição import Instituicao
from autocarro import Autocarro
from rota import Rota
from paragem import Paragem
from abastecimento import Abastecimento
from manutenção import Manutencao
from datetime import date

def main():
    # OBJECTOS DA CLASSE PESSOA

    pessoa1 = Pessoa(1, "Ana Pedro", "Benguela", "923456789",
                     date(2005, 5, 10), 21, "123456789LA045", "ana@gmail.com")

    pessoa2 = Pessoa(2, "Carlos Manuel", "Lobito", "924567890",
                     date(2004, 3, 15), 22, "987654321LA045", "carlos@gmail.com")

    # CONSULTA E GETTERS

    print("\n===== DADOS DAS PESSOAS =====")
    print(pessoa1.consultarDados())
    print(pessoa2.consultarDados())

    print("\n===== TESTE DOS GETTERS =====")
    print(pessoa1.get_id_pessoa(), pessoa1.get_nome(),
          pessoa1.get_morada(), pessoa1.get_telefone(),
          pessoa1.get_data_nasc(), pessoa1.get_idade(),
          pessoa1.get_nro_BI(), pessoa1.get_email())

    # TESTE DOS SETTERS

    print("\n===== TESTE DOS SETTERS =====")

    pessoa1.set_id_pessoa(3)
    pessoa1.set_nome("Ana Maria Pedro")
    pessoa1.set_morada("Lobito")
    pessoa1.set_telefone("923111222")
    pessoa1.set_data_nasc(date(2005, 6, 15))
    pessoa1.set_idade(21)
    pessoa1.set_nro_BI("111222333LA045")
    pessoa1.set_email("anamaria@gmail.com")

    pessoa2.set_nome("Carlos José Manuel")
    pessoa2.set_email("carlosjose@gmail.com")

    print(pessoa1.consultarDados())
    print(pessoa2.consultarDados())

    # TESTE DAS VALIDAÇÕES

    print("\n===== TESTE DAS VALIDAÇÕES =====")

    try:
        pessoa1.set_id_pessoa(-1)
    except ValueError as erro:
        print("ID:", erro)

    try:
        pessoa2.set_nome("")
    except ValueError as erro:
        print("Nome:", erro)

    try:
        pessoa1.set_morada("")
    except ValueError as erro:
        print("Morada:", erro)

    try:
        pessoa2.set_telefone("")
    except ValueError as erro:
        print("Telefone:", erro)

    try:
        pessoa1.set_data_nasc(date(2030, 1, 1))
    except ValueError as erro:
        print("Data futura:", erro)

    try:
        pessoa2.set_data_nasc("10/05/2005")
    except TypeError as erro:
        print("Tipo da data:", erro)

    try:
        pessoa1.set_idade(-5)
    except ValueError as erro:
        print("Idade negativa:", erro)

    try:
        pessoa2.set_idade(30)
    except ValueError as erro:
        print("Idade incompatível:", erro)

    try:
        pessoa1.set_nro_BI("")
    except ValueError as erro:
        print("BI:", erro)

    try:
        pessoa2.set_email("anaemail.com")
    except ValueError as erro:
        print("Email:", erro)

    # TESTE DOS MÉTODOS OPERACIONAIS

    print("\n===== MÉTODOS OPERACIONAIS =====")

    print(pessoa1.cadastrar_pessoa())
    print(pessoa2.cadastrar_pessoa())

    print(pessoa1.editarDados(
        nome="Ana Pedro Silva",
        morada="Luanda",
        email="anasilva@gmail.com"
    ))

    print(pessoa2.editarDados(
        nome="Carlos Manuel José",
        morada="Benguela",
        telefone="925555666"
    ))

    print("\n===== DADOS APÓS EDIÇÃO =====")
    print(pessoa1.consultarDados())
    print(pessoa2.consultarDados())

    print("\n===== ELIMINAÇÃO =====")
    print(pessoa1.Eliminar_pessoa())
    print(pessoa2.Eliminar_pessoa())




# OBJECTOS DA CLASSE ESTUDANTE

estudante1 = Estudante(
    5, "Maria João", "Benguela", "923456789",
    date(2005, 5, 10), 21, "123456789LA045", "maria@gmail.com",
    1, 2023001, 3, "Diurno", "Engenharia Informática"
)

estudante2 = Estudante(
    6, "Paulo Manuel", "Lobito", "924567890",
    date(2004, 3, 15), 22, "987654321LA045", "paulo@gmail.com",
    2, 2023002, 2, "Pós-laboral", "Engenharia Informática"
)


# CONSULTA E GETTERS

print("\n===== DADOS DOS ESTUDANTES =====")
print(estudante1.Consultar_estudante())
print(estudante2.Consultar_estudante())

print("\n===== TESTE DOS GETTERS =====")
print("Nome:", estudante1.get_nome())
print("Idade:", estudante2.get_idade())
print("Matrícula:", estudante1.get_nro_matricula())
print("Curso:", estudante2.get_curso())


# TESTE DOS SETTERS

print("\n===== TESTE DOS SETTERS =====")

estudante1.set_nome("Maria João Pedro")
estudante2.set_curso("Engenharia de Telecomunicações")

print(estudante1.get_nome())
print(estudante2.get_curso())


# TESTE DAS VALIDAÇÕES

print("\n===== TESTE DAS VALIDAÇÕES =====")

try:
    estudante1.set_id_estudante(-1)
except ValueError as erro:
    print("ID do estudante:", erro)

try:
    estudante2.set_nro_matricula(0)
except ValueError as erro:
    print("Número de matrícula:", erro)

try:
    estudante1.set_ano_escolar(-2)
except ValueError as erro:
    print("Ano escolar:", erro)

try:
    estudante2.set_turno("")
except ValueError as erro:
    print("Turno:", erro)

try:
    estudante1.set_curso("")
except ValueError as erro:
    print("Curso:", erro)


# TESTE DOS MÉTODOS OPERACIONAIS

print("\n===== CADASTRO DE ESTUDANTES =====")
print(estudante1.Cadastrar_estudante())
print(estudante2.Cadastrar_estudante())

print("\n===== EDIÇÃO DE ESTUDANTES =====")

print(estudante1.Editar_estudante(
    nome="Maria João Silva",
    morada="Luanda",
    ano_escolar=4
))

print(estudante2.Editar_estudante(
    nome="Paulo Manuel José",
    telefone="925555666",
    curso="Engenharia de Telecomunicações"
))

print("\n===== DADOS APÓS EDIÇÃO =====")
print(estudante1.Consultar_estudante())
print(estudante2.Consultar_estudante())

print("\n===== ELIMINAÇÃO DE ESTUDANTES =====")
print(estudante1.Eliminar_estudante())
print(estudante2.Eliminar_estudante())




# OBJECTOS DA CLASSE FUNCIONARIO

funcionario1 = Funcionario(
    7, "João Pedro", "Benguela", "923456789",
    date(1990, 5, 10), 36, "123456789LA045", "joao@gmail.com",
    1, "Motorista", date(2020, 3, 15), "Transportes", 180000.00, "Diurno"
)

funcionario2 = Funcionario(
    8, "Ana Manuel", "Lobito", "924567890",
    date(1988, 3, 15), 38, "987654321LA045", "ana@gmail.com",
    2, "Administrativa", date(2019, 6, 10), "Administração", 220000.00, "Pós-laboral"
)


# CONSULTA E GETTERS

print("\n===== DADOS DOS FUNCIONÁRIOS =====")
print(funcionario1.Consultar_funcionario())
print(funcionario2.Consultar_funcionario())

print("\n===== GETTERS =====")
print(funcionario1.get_nome(), funcionario1.get_cargo())
print(funcionario2.get_idade(), funcionario2.get_salario())


# TESTE DOS SETTERS

print("\n===== SETTERS =====")
funcionario1.set_nome("João Pedro Silva")
funcionario2.set_cargo("Gestora")

print(funcionario1.get_nome())
print(funcionario2.get_cargo())


# TESTE DAS VALIDAÇÕES

print("\n===== VALIDAÇÕES =====")

try:
    funcionario1.set_id_funcionario(-1)
except ValueError as erro:
    print("ID:", erro)

try:
    funcionario2.set_cargo("")
except ValueError as erro:
    print("Cargo:", erro)

try:
    funcionario1.set_data_admissao(date(2030, 1, 1))
except ValueError as erro:
    print("Data:", erro)

try:
    funcionario2.set_departamento("")
except ValueError as erro:
    print("Departamento:", erro)

try:
    funcionario1.set_salario(-1000)
except ValueError as erro:
    print("Salário:", erro)

try:
    funcionario2.set_turno("")
except ValueError as erro:
    print("Turno:", erro)


# MÉTODOS OPERACIONAIS

print("\n===== CADASTRO =====")
print(funcionario1.Cadastrar_funcionario())
print(funcionario2.Cadastrar_funcionario())

print("\n===== EDIÇÃO =====")
print(funcionario1.Editar_Funcionario(cargo="Motorista Sénior", salario=200000.00))
print(funcionario2.Editar_Funcionario(departamento="Recursos Humanos", turno="Diurno"))

print("\n===== DADOS APÓS EDIÇÃO =====")
print(funcionario1.Consultar_funcionario())
print(funcionario2.Consultar_funcionario())

print("\n===== ELIMINAÇÃO =====")
print(funcionario1.Eliminar_funcionario())
print(funcionario2.Eliminar_funcionario())



# OBJECTOS DA CLASSE MOTORISTA

motorista1 = Motorista(
    9, "António Pedro", "Benguela", "923456789",
    date(1985, 5, 10), 41, "123456789LA045", "antonio@gmail.com",
    3, "Motorista", date(2015, 3, 15), "Transportes", 200000.00, "Diurno",
    1, "LD-12345", "B", date(2030, 5, 10), 10, "Activo", date(2015, 5, 10)
)

motorista2 = Motorista(
    10, "Carlos Manuel", "Lobito", "924567890",
    date(1990, 3, 15), 36, "987654321LA045", "carlos@gmail.com",
    4, "Motorista", date(2018, 6, 10), "Transportes", 180000.00, "Pós-laboral",
    2, "LD-67890", "C", date(2028, 3, 15), 6, "Activo", date(2018, 3, 15)
)


# CONSULTA E GETTERS

print("\n===== DADOS DOS MOTORISTAS =====")
print(motorista1.consultar_motorista())
print(motorista2.consultar_motorista())

print("\n===== GETTERS =====")
print(motorista1.get_nome(), motorista1.get_cargo())
print(motorista2.get_numero_carta(), motorista2.get_anos_experiencia())


# TESTE DOS SETTERS

print("\n===== SETTERS =====")
motorista1.set_nome("António Pedro Silva")
motorista2.set_categoria_carta("D")

print(motorista1.get_nome())
print(motorista2.get_categoria_carta())


# TESTE DAS VALIDAÇÕES

print("\n===== VALIDAÇÕES =====")

try:
    motorista1.set_id_motorista(-1)
except ValueError as erro:
    print("ID:", erro)

try:
    motorista2.set_numero_carta("")
except ValueError as erro:
    print("Número da carta:", erro)

try:
    motorista1.set_categoria_carta("")
except ValueError as erro:
    print("Categoria:", erro)

try:
    motorista2.set_validade_carta("10/05/2030")
except TypeError as erro:
    print("Validade:", erro)

try:
    motorista1.set_anos_experiencia(-2)
except ValueError as erro:
    print("Experiência:", erro)

try:
    motorista2.set_estado_motorista("")
except ValueError as erro:
    print("Estado:", erro)

try:
    motorista1.set_data_emissao_carta("10/05/2015")
except TypeError as erro:
    print("Data de emissão:", erro)


# MÉTODOS OPERACIONAIS

print("\n===== CADASTRO =====")
motorista1.cadastrar_motorista()
motorista2.cadastrar_motorista()

print("\n===== EDIÇÃO =====")
motorista1.editar_motorista(
    nome="António Pedro Silva",
    numero_carta="LD-54321",
    anos_experiencia=11
)

motorista2.editar_motorista(
    cargo="Motorista Sénior",
    categoria_carta="D",
    estado_motorista="Activo"
)

print("\n===== DADOS APÓS EDIÇÃO =====")
print(motorista1.consultar_motorista())
print(motorista2.consultar_motorista())

print("\n===== VERIFICAÇÃO DA CARTA =====")
motorista1.verificar_validade_carta()
motorista2.verificar_validade_carta()

print("\n===== ELIMINAÇÃO =====")
motorista1.eliminar_motorista()
motorista2.eliminar_motorista()





from datetime import time

# OBJECTOS DA CLASSE ROTA
rota1 = Rota(
    1, "Benguela", "Lobito", 45, 35.5,
    "Activa", time(7, 30), time(8, 15)
)

rota2 = Rota(
    2, "Lobito", "Catumbela", 30, 20.0,
    "Activa", time(9, 0), time(9, 30)
)

# CONSULTAR ROTAS
print("\n========== ROTAS ==========")
print(rota1.Consultar_rota())
print()
print(rota2.Consultar_rota())

# TESTAR GETTERS
print("\n========== GETTERS ==========")
print("Origem da rota 1:", rota1.get_origem())
print("Destino da rota 1:", rota1.get_destino())
print("Distância da rota 2:", rota2.get_distancia())
print("Estado da rota 2:", rota2.get_estado_rota())

# TESTAR SETTERS
print("\n========== SETTERS ==========")
rota1.set_origem("Benguela Centro")
rota2.set_estado_rota("Inactiva")

print("Nova origem:", rota1.get_origem())
print("Novo estado:", rota2.get_estado_rota())

# TESTAR VALIDAÇÕES
print("\n========== VALIDAÇÕES ==========")

try:
    rota1.set_id_rota(-1)
except ValueError as erro:
    print("Erro no ID:", erro)

try:
    rota2.set_origem("")
except ValueError as erro:
    print("Erro na origem:", erro)

try:
    rota1.set_destino("")
except ValueError as erro:
    print("Erro no destino:", erro)

try:
    rota2.set_duracao(-10)
except ValueError as erro:
    print("Erro na duração:", erro)

try:
    rota1.set_distancia(-5)
except ValueError as erro:
    print("Erro na distância:", erro)

try:
    rota2.set_estado_rota("")
except ValueError as erro:
    print("Erro no estado:", erro)

try:
    rota1.set_hora_partida("07:30")
except TypeError as erro:
    print("Erro na hora de partida:", erro)

try:
    rota2.set_hora_chegada("09:30")
except TypeError as erro:
    print("Erro na hora de chegada:", erro)

# TESTAR MÉTODOS OPERACIONAIS
print("\n========== MÉTODOS OPERACIONAIS ==========")

print(rota1.Cadastrar_rota())
print(rota2.Cadastrar_rota())

print("\nConsulta da rota 1:")
print(rota1.Consultar_rota())

print("\nConsulta da rota 2:")
print(rota2.Consultar_rota())

print("\nEdição da rota 1:")
print(rota1.Editar_rota(
    origem="Benguela",
    destino="Baía Farta",
    duracao=60,
    distancia=55.0,
    estado_rota="Activa",
    hora_partida=time(10, 0),
    hora_chegada=time(11, 0)
))

print("\nEdição da rota 2:")
print(rota2.Editar_rota(
    destino="Benguela",
    duracao=40
))

print("\nRotas após edição:")
print(rota1)
print()
print(rota2)

print("\nEliminação:")
print(rota1.Eliminar_rota())
print(rota2.Eliminar_rota())







# OBJECTOS DA CLASSE PARAGEM

paragem1 = Paragem(
    1, "Benguela", "Paragem Central",
    "Próximo ao mercado municipal", 1
)

paragem2 = Paragem(
    2, "Lobito", "Paragem da Restinga",
    "Próximo à praia", 2
)


# CONSULTA E GETTERS

print("\n===== DADOS DAS PARAGENS =====")
print(paragem1.consultar_paragem())
print(paragem2.consultar_paragem())

print("\n===== GETTERS =====")
print(paragem1.get_localizacao(), paragem1.get_nome())
print(paragem2.get_ponto_referencia(), paragem2.get_ordem_paragem())


# TESTE DOS SETTERS

print("\n===== SETTERS =====")
paragem1.set_nome("Paragem do Mercado")
paragem2.set_localizacao("Lobito - Restinga")

print(paragem1.get_nome())
print(paragem2.get_localizacao())


# TESTE DAS VALIDAÇÕES

print("\n===== VALIDAÇÕES =====")

try:
    paragem1.set_id_paragem(-1)
except ValueError as erro:
    print("ID:", erro)

try:
    paragem2.set_localizacao("")
except ValueError as erro:
    print("Localização:", erro)

try:
    paragem1.set_nome(123)
except ValueError as erro:
    print("Nome:", erro)

try:
    paragem2.set_ponto_referencia("")
except ValueError as erro:
    print("Ponto de referência:", erro)

try:
    paragem1.set_ordem_paragem(0)
except ValueError as erro:
    print("Ordem:", erro)


# MÉTODOS OPERACIONAIS

print("\n===== CADASTRO =====")
paragem1.cadastrar_paragem()
paragem2.cadastrar_paragem()

print("\n===== EDIÇÃO =====")
paragem1.editar_paragem(nome="Paragem do Hospital", ordem_paragem=3)
paragem2.editar_paragem(
    localizacao="Lobito - Caponte",
    ponto_referencia="Próximo ao mercado"
)

print("\n===== DADOS APÓS EDIÇÃO =====")
print(paragem1.consultar_paragem())
print(paragem2.consultar_paragem())

print("\n===== ELIMINAÇÃO =====")
paragem1.eliminar_paragem()
paragem2.eliminar_paragem()




# OBJECTOS DA CLASSE AUTOCARRO

autocarro1 = Autocarro(
    1, "LD-12-34-AB", "Toyota", "Coaster", "Branco",
    30, 45000.0, 2020, "Disponível"
)

autocarro2 = Autocarro(
    2, "BG-56-78-CD", "Mercedes-Benz", "Sprinter", "Azul",
    25, 62000.0, 2018, "Em manutenção"
)


# CONSULTA E GETTERS

print("\n===== DADOS DOS AUTOCARROS =====")
print(autocarro1.consultar_autocarro())
print(autocarro2.consultar_autocarro())

print("\n===== GETTERS =====")
print(autocarro1.get_numero_matricula(), autocarro1.get_marca())
print(autocarro2.get_lotacao(), autocarro2.get_kilometragem())


# TESTE DOS SETTERS

print("\n===== SETTERS =====")
autocarro1.set_cor("Amarelo")
autocarro2.set_estado("Disponível")

print(autocarro1.get_cor())
print(autocarro2.get_estado())


# TESTE DAS VALIDAÇÕES

print("\n===== VALIDAÇÕES =====")

try:
    autocarro1.set_id_autocarro(-1)
except ValueError as erro:
    print("ID:", erro)

try:
    autocarro2.set_numero_matricula("")
except ValueError as erro:
    print("Matrícula:", erro)

try:
    autocarro1.set_marca("")
except ValueError as erro:
    print("Marca:", erro)

try:
    autocarro2.set_modelo("")
except ValueError as erro:
    print("Modelo:", erro)

try:
    autocarro1.set_cor("")
except ValueError as erro:
    print("Cor:", erro)

try:
    autocarro2.set_lotacao(-5)
except ValueError as erro:
    print("Lotação:", erro)

try:
    autocarro1.set_kilometragem(-1000.0)
except ValueError as erro:
    print("Kilometragem:", erro)

try:
    autocarro2.set_ano_fabrico(date.today().year + 1)
except ValueError as erro:
    print("Ano de fabrico futuro:", erro)

try:
    autocarro1.set_ano_fabrico(date.today().year - 31)
except ValueError as erro:
    print("Ano de fabrico antigo:", erro)

try:
    autocarro2.set_estado("")
except ValueError as erro:
    print("Estado:", erro)

try:
    autocarro1.atualizar_quilometragem(40000.0)
except ValueError as erro:
    print("Actualização da quilometragem:", erro)


# MÉTODOS OPERACIONAIS

print("\n===== CADASTRO =====")
autocarro1.cadastrar_autocarro()
autocarro2.cadastrar_autocarro()

print("\n===== EDIÇÃO =====")
autocarro1.editar_autocarro(
    cor="Branco",
    lotacao=35,
    estado="Em serviço"
)

autocarro2.editar_autocarro(
    lotacao=28,
    estado="Disponível"
)

print("\n===== ACTUALIZAÇÃO DA QUILOMETRAGEM =====")
autocarro1.atualizar_quilometragem(48000.0)
autocarro2.atualizar_quilometragem(65000.0)

print("\n===== DADOS APÓS EDIÇÃO =====")
print(autocarro1.consultar_autocarro())
print(autocarro2.consultar_autocarro())

print("\n===== ELIMINAÇÃO =====")
autocarro1.eliminar_autocarro()
autocarro2.eliminar_autocarro()




# OBJECTOS DA CLASSE ABASTECIMENTO

abastecimento1 = Abastecimento(
    1, date(2026, 12, 10), 300.00, 45000.0,
    50.0, "Gasóleo", "Sonangol"
)

abastecimento2 = Abastecimento(
    2, date(2026, 12, 15), 350.00, 62000.0,
    40.0, "Gasolina", "Pumangol"
)


# REGISTO DOS ABASTECIMENTOS

abastecimento1.registar_abastecimento()
abastecimento2.registar_abastecimento()


# CONSULTA E GETTERS

print("\n===== DADOS DOS ABASTECIMENTOS =====")
print(abastecimento1)
print(abastecimento2)

print("\n===== GETTERS =====")
print(abastecimento1.get_data_abastecimento(), abastecimento1.get_tipo_combustivel())
print(abastecimento2.get_nome_posto_abast(), abastecimento2.get_custo_total())


# TESTE DOS SETTERS

print("\n===== SETTERS =====")
abastecimento1.set_tipo_combustivel("Gasolina")
abastecimento2.set_nome_posto_abast("Sonangol")

print(abastecimento1.get_tipo_combustivel())
print(abastecimento2.get_nome_posto_abast())


# TESTE DAS VALIDAÇÕES

print("\n===== VALIDAÇÕES =====")

try:
    abastecimento1.set_id_abastecimento(-1)
except ValueError as erro:
    print("ID:", erro)

try:
    abastecimento2.set_id_abastecimento(1)
except ValueError as erro:
    print("ID duplicado:", erro)

try:
    abastecimento1.set_data_abastecimento("10/12/2026")
except TypeError as erro:
    print("Data:", erro)

try:
    abastecimento2.set_preco_litro(-100)
except ValueError as erro:
    print("Preço por litro:", erro)

try:
    abastecimento1.set_kilometragem(-500)
except ValueError as erro:
    print("Quilometragem:", erro)

try:
    abastecimento2.set_litros(0)
except ValueError as erro:
    print("Litros:", erro)

try:
    abastecimento1.set_tipo_combustivel("")
except ValueError as erro:
    print("Tipo de combustível:", erro)

try:
    abastecimento2.set_nome_posto_abast("")
except ValueError as erro:
    print("Nome do posto:", erro)

try:
    abastecimento1.set_custo_total(-100)
except ValueError as erro:
    print("Custo total:", erro)


# MÉTODOS OPERACIONAIS

print("\n===== CONSULTA POR ID =====")
print(Abastecimento.consultar_abastecimento(1))
print(Abastecimento.consultar_abastecimento(2))

print("\n===== EDIÇÃO =====")
abastecimento1.editar_abastecimento(
    preco_litro=320.00,
    litros=55.0,
    tipo_combustivel="Gasóleo"
)

abastecimento2.editar_abastecimento(
    kilometragem=65000.0,
    nome_posto_abast="Pumangol Lobito"
)

print("\n===== DADOS APÓS EDIÇÃO =====")
print(abastecimento1)
print(abastecimento2)

print("\n===== HISTÓRICO DE ABASTECIMENTOS =====")
for abastecimento in Abastecimento.consultar_historico_abast():
    print(abastecimento)

print("\n===== FORMULÁRIOS =====")
abastecimento1.imprimir_formulario_abast()
abastecimento2.imprimir_formulario_abast()




from datetime import date


class Manutencao:
    __historico: list["Manutencao"] = []

    def __init__(
        self,
        id_manutencao: int,
        data_manutencao: date,
        local_manutencao: str,
        nome_oficina: str,
        custo: float,
        tipo_manutencao: str,
        prox_revisao: date,
        descricao: str,
    ) -> None:

        self.set_id_manutencao(id_manutencao)
        self.set_data_manutencao(data_manutencao)
        self.set_local_manutencao(local_manutencao)
        self.set_nome_oficina(nome_oficina)
        self.set_custo(custo)
        self.set_tipo_manutencao(tipo_manutencao)
        self.set_prox_revisao(prox_revisao)
        self.set_descricao(descricao)

    @staticmethod
    def __texto(valor: str, campo: str) -> str:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError(f"{campo} não pode estar vazio.")
        return valor.strip()

    # GETTERS
    def get_id_manutencao(self) -> int:
        return self.__id_manutencao

    def get_data_manutencao(self) -> date:
        return self.__data_manutencao

    def get_local_manutencao(self) -> str:
        return self.__local_manutencao

    def get_nome_oficina(self) -> str:
        return self.__nome_oficina

    def get_custo(self) -> float:
        return self.__custo

    def get_tipo_manutencao(self) -> str:
        return self.__tipo_manutencao

    def get_prox_revisao(self) -> date:
        return self.__prox_revisao

    def get_descricao(self) -> str:
        return self.__descricao



    # SETTERS
    def set_id_manutencao(self, valor: int) -> None:
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValueError("ID de manutenção inválido.")
        for item in Manutencao.__historico:
            if item is not self and item.__id_manutencao == valor:
                raise ValueError("Já existe uma manutenção com este ID.")
        self.__id_manutencao = valor

    def set_data_manutencao(self, valor: date) -> None:
        if not isinstance(valor, date):
            raise TypeError("A data da manutenção deve ser do tipo date.")
        self.__data_manutencao = valor

    def set_local_manutencao(self, valor: str) -> None:
        self.__local_manutencao = self.__texto(valor, "Local da manutenção")

    def set_nome_oficina(self, valor: str) -> None:
        self.__nome_oficina = self.__texto(valor, "Nome da oficina")

    def set_custo(self, valor: float) -> None:
        if not isinstance(valor, (int, float)) or isinstance(valor, bool) or valor < 0:
            raise ValueError("O custo não pode ser negativo.")
        self.__custo = float(valor)

    def set_tipo_manutencao(self, valor: str) -> None:
        self.__tipo_manutencao = self.__texto(valor, "Tipo de manutenção")

    def set_prox_revisao(self, valor: date) -> None:
        if not isinstance(valor, date):
            raise TypeError("A próxima revisão deve ser do tipo date.")
        self.__prox_revisao = valor

    def set_descricao(self, valor: str) -> None:
        self.__descricao = self.__texto(valor, "Descrição")

    # MÉTODOS OPERACIONAIS
    def registar_manutencao(self) -> None:
        existente = Manutencao.consultar_manutencao(self.__id_manutencao)
        if existente is not None and existente is not self:
            raise ValueError("Já existe uma manutenção com este ID.")
        if self not in Manutencao.__historico:
            Manutencao.__historico.append(self)

    @classmethod
    def consultar_manutencao(cls, id_manutencao: int) -> "Manutencao | None":
        for item in cls.__historico:
            if item.__id_manutencao == id_manutencao:
                return item
        return None

    def editar_manutencao(
        self,
        custo: float | None = None,
        descricao: str | None = None,
        prox_revisao: date | None = None,
    ) -> None:
        if custo is not None:
            self.set_custo(custo)
        if descricao is not None:
            self.set_descricao(descricao)
        if prox_revisao is not None:
            self.set_prox_revisao(prox_revisao)

    @classmethod
    def consultar_historico_manut(cls) -> list["Manutencao"]:
        return list(cls.__historico)

    def imprimir_formulario_manut(self) -> str:
        texto = str(self)
        print(texto)
        return texto

    def __str__(self) -> str:
        return (
            f"[Manutenção #{self.__id_manutencao}] "
            f"{self.__nome_oficina} ({self.__tipo_manutencao}) "
            f"- {self.__custo:.2f}"
        )


        # Criar objectos da classe Instituicao
        instituicao1 = Instituicao(
            1,
            "Instituto Superior Politécnico de Benguela",
            "Benguela",
            "923000000",
            "5000000000",
            "info@ispb.ao"
        )

        instituicao2 = Instituicao(
            2,
            "Universidade Katyavala Bwila",
            "Benguela",
            "944000000",
            "5000000001",
            "contacto@ukb.ao"
        )

        # Testar o método de cadastro
        print("\nCADASTRO:")
        print(instituicao1.cadastrar_instituicao())
        print(instituicao2.cadastrar_instituicao())

        # Consultar os dados
        print("\nDADOS DAS INSTITUIÇÕES:")
        print(instituicao1)
        print(instituicao2)

        # Testar a edição dos dados
        print("\nEDIÇÃO:")
        print(instituicao1.editar_dados_instituicao(
            nome="ISPB",
            localizacao="Benguela, Angola"
        ))

        print(instituicao2.editar_dados_instituicao(
            nome="UKB",
            localizacao="Benguela, Angola"
        ))

        # Consultar os dados actualizados
        print("\nDADOS ACTUALIZADOS:")
        print(instituicao1.consultar_instituicao())
        print(instituicao2.consultar_instituicao())

        # Testar getters e setters
        print("\nTESTE DOS GETTERS E SETTERS:")
        instituicao1.set_contacto("944000000")
        instituicao2.set_contacto("923000001")

        print("Nome:", instituicao1.get_nome())
        print("Novo contacto:", instituicao1.get_contacto())

        print("Nome:", instituicao2.get_nome())
        print("Novo contacto:", instituicao2.get_contacto())

        # Testar validações
        print("\nTESTE DAS VALIDAÇÕES:")

        try:
            instituicao1.set_contacto("")
        except ValueError as erro:
            print("Contacto:", erro)

        try:
            instituicao2.set_contacto("")
        except ValueError as erro:
            print("Contacto:", erro)

    if __name__ == "__main__":
        main()


if __name__ == "__main__":
    main()