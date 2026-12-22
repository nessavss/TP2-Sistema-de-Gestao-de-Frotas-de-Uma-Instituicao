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
from datetime import time


def main():
    # OBJECTOS DA CLASSE PESSOA
    # Instanciação de dois objectos da classe Pessoa

    pessoa1 = Pessoa(1, "Ana Pedro", "Benguela", "923456789",
                     date(2005, 5, 10), 21, "123456789LA045", "ana@gmail.com")

    pessoa2 = Pessoa(2, "Carlos Manuel", "Lobito", "924567890",
                     date(2004, 3, 15), 22, "987654321LA045", "carlos@gmail.com")

    # CONSULTA E GETTERS
    # Consulta dos dados completos de cada pessoa

    print("\n===== DADOS DAS PESSOAS =====")
    print(pessoa1.consultarDados(), "\n")
    print(pessoa2.consultarDados(), "\n")

    # Teste de alguns métodos Get para obter os valores dos atributos privados.

    print("\n===== TESTE DOS GETTERS =====")
    print("ID:", pessoa1.get_id_pessoa())
    print("Nome:", pessoa1.get_nome())
    print("Idade:", pessoa2.get_idade())
    print("Email:", pessoa2.get_email())

    # TESTE DOS SETTERS
    # Alteração de alguns atributos dos objectos

    print("\n===== TESTE DOS SETTERS =====")

    pessoa1.set_nome("Ana Maria Pedro")
    pessoa1.set_telefone("923111222")
    pessoa1.set_email("anamaria@gmail.com")

    pessoa2.set_morada("Benguela")
    pessoa2.set_nro_BI("444555666LA045")

    # Consulta dos dados para verificar as alterações efectuadas.

    print("\n", pessoa1.consultarDados())
    print("\n", pessoa2.consultarDados())

    # TESTE DAS VALIDAÇÕES
    # Cada tentativa utiliza um valor inválido para testar o lançamento da excepção

    print("\n===== TESTE DAS VALIDAÇÕES =====")

    # Teste da validação do ID: não permite valores menores ou iguais a zero.
    try:
        pessoa1.set_id_pessoa(-1)
    except ValueError as erro:
        print("ID:", erro)

    # Teste da validação do nome: não permite nomes vazios.
    try:
        pessoa2.set_nome("")
    except ValueError as erro:
        print("Nome:", erro)

    # Teste da validação da morada: não permite moradas vazias.
    try:
        pessoa1.set_morada("")
    except ValueError as erro:
        print("Morada:", erro)

    # Teste da validação do telefone: não permite telefones vazios.
    try:
        pessoa2.set_telefone("")
    except ValueError as erro:
        print("Telefone:", erro)

    # Teste da validação da data de nascimento: não permite datas futuras.
    try:
        pessoa1.set_data_nasc(date(2030, 1, 1))
    except ValueError as erro:
        print("Data futura:", erro)

    # Teste da validação do tipo de dado: exige que a data seja do tipo date.
    try:
        pessoa2.set_data_nasc("10/05/2005")
    except TypeError as erro:
        print("Tipo da data:", erro)

    # Teste da validação da idade: não permite idades negativas.
    try:
        pessoa1.set_idade(-5)
    except ValueError as erro:
        print("Idade negativa:", erro)

    # Teste da correspondência da idade: verifica se a idade corresponde à data de nascimento.
    try:
        pessoa2.set_idade(30)
    except ValueError as erro:
        print("Idade incompatível:", erro)

    # Teste da validação do número do BI: não permite valores vazios.
    try:
        pessoa1.set_nro_BI("")
    except ValueError as erro:
        print("BI:", erro)

    # Teste da validação do email: exige a presença de @ e de um ponto no domínio.
    try:
        pessoa2.set_email("anaemail.com")
    except ValueError as erro:
        print("Email:", erro)

    # TESTE DOS MÉTODOS OPERACIONAIS, para cadastro, edição etc dos dados das pessoas

    print("\n===== MÉTODOS OPERACIONAIS =====")

    # Teste do método de cadastro das duas pessoas.
    print(pessoa1.cadastrar_pessoa())
    print(pessoa2.cadastrar_pessoa())

    # Teste da edição de alguns dados da primeira pessoa.
    print(pessoa1.editarDados(
        nome="Ana Pedro Silva",
        morada="Luanda",
        email="anasilva@gmail.com"
    ))

    # Teste da edição de alguns dados da segunda pessoa.
    print(pessoa2.editarDados(
        nome="Carlos Manuel José",
        morada="Benguela",
        telefone="925555666"
    ))

    # Verificação dos dados depois das alterações efectuadas

    print("\n===== DADOS APÓS EDIÇÃO =====")
    print("\n", pessoa1.consultarDados())
    print("\n", pessoa2.consultarDados())

    # TESTE DO MÉTODO ESPECIAL

    print("\n===== TESTE DO MÉTODO ESPECIAL __str__ =====")

    print("\n", pessoa1)
    print("\n", pessoa2)

    # Teste do método responsável por devolver uma mensagem de confirmação da eliminação da pessoa.

    print("\n===== ELIMINAÇÃO =====")

    print(pessoa1.Eliminar_pessoa())
    print(pessoa2.Eliminar_pessoa())

    # OBJECTOS DA CLASSE ESTUDANTE
    # instanciação dos 2 objetos da classe estudante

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

    # Apresentação dos dados dos dois estudantes através do método de consulta
    print("\n===== DADOS DOS ESTUDANTES =====")
    print(estudante1.Consultar_estudante())
    print("\n", estudante2.Consultar_estudante())

    # Teste dos métodos getters para obter os valores dos atributos dos estudantes
    print("\n===== TESTE DOS GETTERS =====")
    print("Nome:", estudante1.get_nome())
    print("Idade:", estudante2.get_idade())
    print("Matrícula:", estudante1.get_nro_matricula())
    print("Curso:", estudante2.get_curso())

    # TESTE DOS SETTERS

    # Teste dos métodos setters para alterar os dados dos estudantes
    print("\n===== TESTE DOS SETTERS =====")

    # Alteração do nome do primeiro estudante
    estudante1.set_nome("Maria João Pedro")

    # Alteração do curso do segundo estudante
    estudante2.set_curso("Engenharia de Telecomunicações")

    # Apresentação dos novos valores dos atributos alterados
    print(estudante1.get_nome())
    print(estudante2.get_curso())

    # TESTE DAS VALIDAÇÕES

    # Verificação do funcionamento das validações dos setters
    print("\n===== TESTE DAS VALIDAÇÕES =====")

    # Teste da validação do ID do estudante com um valor negativo
    try:
        estudante1.set_id_estudante(-1)
    except ValueError as erro:
        print("ID do estudante:", erro)

    # Teste da validação do número de matrícula com valor igual a zero
    try:
        estudante2.set_nro_matricula(0)
    except ValueError as erro:
        print("Número de matrícula:", erro)

    # Teste da validação do ano escolar com um valor negativo
    try:
        estudante1.set_ano_escolar(-2)
    except ValueError as erro:
        print("Ano escolar:", erro)

    # Teste da validação do turno com uma cadeia de caracteres vazia
    try:
        estudante2.set_turno("")
    except ValueError as erro:
        print("Turno:", erro)

    # Teste da validação do curso com uma cadeia de caracteres vazia
    try:
        estudante1.set_curso("")
    except ValueError as erro:
        print("Curso:", erro)

    # TESTE DOS MÉTODOS OPERACIONAIS

    # Teste do método de cadastro dos dois estudantes
    print("\n===== CADASTRO DE ESTUDANTES =====")
    print(estudante1.Cadastrar_estudante())
    print(estudante2.Cadastrar_estudante())

    # Teste do método de edição dos dados dos estudantes
    print("\n===== EDIÇÃO DE ESTUDANTES =====")

    # Edição do nome, da morada e do ano escolar do primeiro estudante
    print(estudante1.Editar_estudante(
        nome="Maria João Silva",
        morada="Luanda",
        ano_escolar=4
    ))

    # Edição do nome, do telefone e do curso do segundo estudante
    print(estudante2.Editar_estudante(
        nome="Paulo Manuel José",
        telefone="925555666",
        curso="Engenharia de Telecomunicações"
    ))

    # Consulta dos dados dos estudantes após as alterações efectuadas
    print("\n===== DADOS APÓS EDIÇÃO =====")
    print(estudante1.Consultar_estudante())
    print("\n", estudante2.Consultar_estudante())

    # Teste do método de eliminação dos estudantes
    print("\n===== ELIMINAÇÃO DE ESTUDANTES =====")
    print(estudante1.Eliminar_estudante())
    print(estudante2.Eliminar_estudante())

    # OBJECTOS DA CLASSE FUNCIONARIO
    # Criação do primeiro objecto da classe Funcionario
    funcionario1 = Funcionario(
        7, "João Pedro", "Benguela", "923456789",
        date(1990, 5, 10), 36, "123456789LA045", "joao@gmail.com",
        1, "Motorista", date(2020, 3, 15), "Transportes", 180000.00, "Diurno"
    )

    # Criação do segundo objecto da classe Funcionario
    funcionario2 = Funcionario(
        8, "Ana Manuel", "Lobito", "924567890",
        date(1988, 3, 15), 38, "987654321LA045", "ana@gmail.com",
        2, "Administrativa", date(2019, 6, 10), "Administração", 220000.00, "Pós-laboral"
    )

    # CONSULTA E GETTERS

    # Apresentação dos dados dos dois funcionários através do método de consulta
    print("\n===== DADOS DOS FUNCIONÁRIOS =====")
    print(funcionario1.Consultar_funcionario())
    print("\n", funcionario2.Consultar_funcionario())

    # Teste dos métodos getters para obter os valores dos atributos herdados e próprios da classe
    print("\n===== GETTERS =====")
    print(funcionario1.get_nome(), funcionario1.get_cargo())
    print("\n", funcionario2.get_idade(), funcionario2.get_salario())

    # TESTE DOS SETTERS

    print("\n===== SETTERS =====")

    # Alteração do nome do primeiro funcionário
    funcionario1.set_nome("João Pedro Silva")

    # Alteração do cargo do segundo funcionário
    funcionario2.set_cargo("Gestora")

    # Apresentação dos novos valores dos atributos alterados
    print(funcionario1.get_nome())
    print(funcionario2.get_cargo())

    # TESTE DAS VALIDAÇÕES

    # Verificação do funcionamento das validações dos setters
    print("\n===== VALIDAÇÕES =====")

    # Teste da validação do ID do funcionário com um valor negativo
    try:
        funcionario1.set_id_funcionario(-1)
    except ValueError as erro:
        print("ID:", erro)

    # Teste da validação do cargo com uma cadeia de caracteres vazia
    try:
        funcionario2.set_cargo("")
    except ValueError as erro:
        print("Cargo:", erro)

    # Teste da validação da data de admissão com uma data futura
    try:
        funcionario1.set_data_admissao(date(2030, 1, 1))
    except ValueError as erro:
        print("Data:", erro)

    # Teste da validação do departamento com uma cadeia de caracteres vazia
    try:
        funcionario2.set_departamento("")
    except ValueError as erro:
        print("Departamento:", erro)

    # Teste da validação do salário com um valor negativo
    try:
        funcionario1.set_salario(-1000)
    except ValueError as erro:
        print("Salário:", erro)

    # Teste da validação do turno com uma cadeia de caracteres vazia
    try:
        funcionario2.set_turno("")
    except ValueError as erro:
        print("Turno:", erro)

    # MÉTODOS OPERACIONAIS

    # Teste do método de cadastro dos dois funcionários
    print("\n===== CADASTRO =====")
    print(funcionario1.Cadastrar_funcionario())
    print(funcionario2.Cadastrar_funcionario())

    # Teste do método de edição dos dados dos funcionários
    print("\n===== EDIÇÃO =====")

    # Alteração do cargo e do salário do primeiro funcionário
    print(funcionario1.Editar_Funcionario(cargo="Motorista Sénior", salario=200000.00))

    # Alteração do departamento e do turno do segundo funcionário
    print(funcionario2.Editar_Funcionario(departamento="Recursos Humanos", turno="Diurno"))

    # Consulta dos dados dos funcionários após as alterações efectuadas
    print("\n===== DADOS APÓS EDIÇÃO =====")
    print(funcionario1.Consultar_funcionario())
    print("\n", funcionario2.Consultar_funcionario())

    # Teste do método de eliminação dos funcionários
    print("\n===== ELIMINAÇÃO =====")
    print(funcionario1.Eliminar_funcionario())
    print(funcionario2.Eliminar_funcionario())

    # OBJETOS DA CLASSE MOTORISTA
    # instanciação de dois objectos da classe Motorista, com os respectivos dados pessoais,
    # profissionais e informações da carta de condução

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
    # Utiliza os getters para obter informações específicas dos atributos herdados e próprios

    print("\n===== DADOS DOS MOTORISTAS =====")
    print(motorista1.consultar_motorista())
    print("\n", motorista2.consultar_motorista())

    print("\n===== GETTERS =====")
    print(motorista1.get_nome(), motorista1.get_cargo())
    print(motorista2.get_numero_carta(), motorista2.get_anos_experiencia())

    # TESTE DOS SETTERS
    # Altera alguns atributos dos motoristas através dos respectivos setters
    # Depois, utiliza os getters para confirmar as alterações realizadas

    print("\n===== SETTERS =====")
    motorista1.set_nome("António Pedro Silva")
    motorista2.set_categoria_carta("D")

    print(motorista1.get_nome())
    print(motorista2.get_categoria_carta())

    # TESTE DAS VALIDAÇÕES
    # Testa as validações dos setters, fornecendo valores inválidos
    # O bloco try executa a operação e o except captura a excepção caso ocorra

    print("\n===== VALIDAÇÕES =====")

    # Verifica se o setter rejeita um ID negativo
    try:
        motorista1.set_id_motorista(-1)
    except ValueError as erro:
        print("ID:", erro)

    # Verifica se o setter rejeita um número de carta vazio
    try:
        motorista2.set_numero_carta("")
    except ValueError as erro:
        print("Número da carta:", erro)

    # Verifica se o setter rejeita uma categoria vazia
    try:
        motorista1.set_categoria_carta("")
    except ValueError as erro:
        print("Categoria:", erro)

    # Verifica se o setter rejeita uma validade que não seja do tipo date
    try:
        motorista2.set_validade_carta("10/05/2030")
    except TypeError as erro:
        print("Validade:", erro)

    # Verifica se o setter rejeita anos de experiência negativos
    try:
        motorista1.set_anos_experiencia(-2)
    except ValueError as erro:
        print("Experiência:", erro)

    # Verifica se o setter rejeita um estado vazio
    try:
        motorista2.set_estado_motorista("")
    except ValueError as erro:
        print("Estado:", erro)

    # Verifica se o setter rejeita uma data de emissão que não seja do tipo date
    try:
        motorista1.set_data_emissao_carta("10/05/2015")
    except TypeError as erro:
        print("Data de emissão:", erro)

    # MÉTODOS OPERACIONAIS

    # CADASTRO
    # apresenta as mensagens devolvidas do método de cadastro

    print("\n===== CADASTRO =====")
    print(motorista1.cadastrar_motorista())
    print(motorista2.cadastrar_motorista())

    # EDIÇÃO
    # Altera alguns dados pessoais, profissionais e da carta de condução dos motoristas
    # Os atributos não indicados permanecem com os valores anteriores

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

    # CONSULTA APÓS EDIÇÃO
    # Consulta novamente os dois motoristas para confirmar as alterações realizadas

    print("\n===== DADOS APÓS EDIÇÃO =====")
    print(motorista1.consultar_motorista())
    print("\n", motorista2.consultar_motorista())

    # VERIFICAÇÃO DA VALIDADE DA CARTA
    # Verifica se as cartas de condução ainda estão dentro do prazo de validade
    # O resultado será True se a carta estiver válida e False se estiver expirada

    print("\n===== VERIFICAÇÃO DA CARTA =====")
    print("Motorista 1:", motorista1.verificar_validade_carta())
    print("Motorista 2:", motorista2.verificar_validade_carta())

    # ELIMINAÇÃO
    # Executa os métodos de eliminação e apresenta as mensagens devolvidas

    print("\n===== ELIMINAÇÃO =====")
    print(motorista1.eliminar_motorista())
    print(motorista2.eliminar_motorista())

    # OBJECTOS DA CLASSE ROTA
    # Instanciação de dois objectos com dados válidos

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
    # Verifica se os getters devolvem correctamente os valores dos atributos

    print("\n========== GETTERS ==========")
    print("Origem da rota 1:", rota1.get_origem())
    print("Destino da rota 1:", rota1.get_destino())
    print("Distância da rota 2:", rota2.get_distancia())
    print("Estado da rota 2:", rota2.get_estado_rota())

    # TESTAR SETTERS
    # Altera os atributos das rotas através dos setters

    print("\n========== SETTERS ==========")

    rota1.set_origem("Benguela Centro")
    rota2.set_estado_rota("Inactiva")

    print("Nova origem:", rota1.get_origem())
    print("Novo estado:", rota2.get_estado_rota())

    # TESTAR VALIDAÇÕES
    # Verifica se os setters identificam valores inválidos e apresentam os erros correspondentes

    print("\n========== VALIDAÇÕES ==========")

    # Teste de ID inválido
    try:
        rota1.set_id_rota(-1)
    except ValueError as erro:
        print("Erro no ID:", erro)

    # Teste de origem vazia
    try:
        rota2.set_origem("")
    except ValueError as erro:
        print("Erro na origem:", erro)

    # Teste de destino vazio
    try:
        rota1.set_destino("")
    except ValueError as erro:
        print("Erro no destino:", erro)

    # Teste de duração negativa
    try:
        rota2.set_duracao(-10)
    except ValueError as erro:
        print("Erro na duração:", erro)

    # Teste de distância negativa
    try:
        rota1.set_distancia(-5)
    except ValueError as erro:
        print("Erro na distância:", erro)

    # Teste de estado vazio
    try:
        rota2.set_estado_rota("")
    except ValueError as erro:
        print("Erro no estado:", erro)

    # Teste de tipo inválido na hora de partida
    try:
        rota1.set_hora_partida("07:30")
    except TypeError as erro:
        print("Erro na hora de partida:", erro)

    # Teste de tipo inválido na hora de chegada
    try:
        rota2.set_hora_chegada("09:30")
    except TypeError as erro:
        print("Erro na hora de chegada:", erro)

    # TESTAR MÉTODOS OPERACIONAIS
    # Verifica o funcionamento dos métodos de cadastro, consulta, edição e eliminação

    print("\n========== MÉTODOS OPERACIONAIS ==========")

    # Testar cadastro das rotas
    print(rota1.Cadastrar_rota())
    print(rota2.Cadastrar_rota())

    # Testar consulta da primeira rota
    print("\nConsulta da rota 1:")
    print(rota1.Consultar_rota())

    # Testar consulta da segunda rota
    print("\nConsulta da rota 2:")
    print(rota2.Consultar_rota())

    # Testar edição da primeira rota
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

    # Testar edição da segunda rota, alterando apenas alguns atributos
    print("\nEdição da rota 2:")
    print(rota2.Editar_rota(
        destino="Benguela",
        duracao=40
    ))

    # Consultar as rotas depois das alterações
    print("\nRotas após edição:")
    print(rota1)
    print()
    print(rota2)

    # Testar eliminação das rotas
    print("\nEliminação:")
    print(rota1.Eliminar_rota())
    print(rota2.Eliminar_rota())

    # OBJECTOS DA CLASSE PARAGEM
    # Criação de dois objectos com dados válidos

    paragem1 = Paragem(
        1, "Benguela", "Paragem Central",
        "Próximo ao mercado municipal", 1
    )

    paragem2 = Paragem(
        2, "Lobito", "Paragem da Restinga",
        "Próximo à praia", 2
    )

    # CONSULTA E GETTERS
    # Testa a consulta dos dados e o funcionamento dos getters

    print("\n===== DADOS DAS PARAGENS =====")
    print(paragem1.consultar_paragem())
    print(paragem2.consultar_paragem())

    print("\n===== GETTERS =====")
    print(paragem1.get_localizacao(), paragem1.get_nome())
    print(paragem2.get_ponto_referencia(), paragem2.get_ordem_paragem())

    # TESTE DOS SETTERS
    # Altera os atributos das paragens através dos setters

    print("\n===== SETTERS =====")

    paragem1.set_nome("Paragem do Mercado")
    paragem2.set_localizacao("Lobito - Restinga")

    print(paragem1.get_nome())
    print(paragem2.get_localizacao())

    # TESTE DAS VALIDAÇÕES
    # Verifica se os setters identificam valores inválidos

    print("\n===== VALIDAÇÕES =====")

    # Teste de ID inválido
    try:
        paragem1.set_id_paragem(-1)
    except ValueError as erro:
        print("ID:", erro)

    # Teste de localização vazia
    try:
        paragem2.set_localizacao("")
    except ValueError as erro:
        print("Localização:", erro)

    # Teste de tipo inválido no nome
    try:
        paragem1.set_nome(123)
    except ValueError as erro:
        print("Nome:", erro)

    # Teste de ponto de referência vazio
    try:
        paragem2.set_ponto_referencia("")
    except ValueError as erro:
        print("Ponto de referência:", erro)

    # Teste de ordem inválida
    try:
        paragem1.set_ordem_paragem(0)
    except ValueError as erro:
        print("Ordem:", erro)

    # MÉTODOS OPERACIONAIS
    # Testa o cadastro, a edição e a eliminação das paragens

    # TESTE DE CADASTRO
    print("\n===== CADASTRO =====")
    print(paragem1.cadastrar_paragem())
    print(paragem2.cadastrar_paragem())

    # TESTE DE EDIÇÃO
    print("\n===== EDIÇÃO =====")

    print(paragem1.editar_paragem(
        nome="Paragem do Hospital",
        ordem_paragem=3
    ))

    print(paragem2.editar_paragem(
        localizacao="Lobito - Caponte",
        ponto_referencia="Próximo ao mercado"
    ))

    # CONSULTAR OS DADOS APÓS A EDIÇÃO
    print("\n===== DADOS APÓS EDIÇÃO =====")
    print(paragem1.consultar_paragem())
    print(paragem2.consultar_paragem())

    # TESTE DE ELIMINAÇÃO
    print("\n===== ELIMINAÇÃO =====")
    print(paragem1.eliminar_paragem())
    print(paragem2.eliminar_paragem())

    # OBJECTOS DA CLASSE AUTOCARRO
    # Instanciação de 2 objectos da classe Autocarro
    autocarro1 = Autocarro(
        1, "LD-12-34-AB", "Toyota", "Coaster", "Branco",
        30, 45000.0, 2020, "Disponível"
    )

    autocarro2 = Autocarro(
        2, "BG-56-78-CD", "Mercedes-Benz", "Sprinter", "Azul",
        25, 62000.0, 2018, "Em manutenção"
    )

    # CONSULTA E GETTERS

    # Consulta dos dados dos autocarros
    print("\n===== DADOS DOS AUTOCARROS =====")
    print(autocarro1.consultar_autocarro())
    print(autocarro2.consultar_autocarro())

    # Obtenção de atributos através dos getters
    print("\n===== GETTERS =====")
    print(autocarro1.get_numero_matricula(), autocarro1.get_marca())
    print(autocarro2.get_lotacao(), autocarro2.get_kilometragem())

    # TESTE DOS SETTERS

    # Alteração de atributos através dos setters
    print("\n===== SETTERS =====")
    autocarro1.set_cor("Amarelo")
    autocarro2.set_estado("Disponível")

    # Verificação das alterações
    print(autocarro1.get_cor())
    print(autocarro2.get_estado())

    # TESTE DAS VALIDAÇÕES

    print("\n===== VALIDAÇÕES =====")

    # Teste de ID inválido
    try:
        autocarro1.set_id_autocarro(-1)
    except ValueError as erro:
        print("ID:", erro)

    # Teste de matrícula vazia
    try:
        autocarro2.set_numero_matricula("")
    except ValueError as erro:
        print("Matrícula:", erro)

    # Teste de marca vazia
    try:
        autocarro1.set_marca("")
    except ValueError as erro:
        print("Marca:", erro)

    # Teste de modelo vazio
    try:
        autocarro2.set_modelo("")
    except ValueError as erro:
        print("Modelo:", erro)

    # Teste de cor vazia
    try:
        autocarro1.set_cor("")
    except ValueError as erro:
        print("Cor:", erro)

    # Teste de lotação negativa
    try:
        autocarro2.set_lotacao(-5)
    except ValueError as erro:
        print("Lotação:", erro)

    # Teste de quilometragem negativa
    try:
        autocarro1.set_kilometragem(-1000.0)
    except ValueError as erro:
        print("Quilometragem:", erro)

    # Teste de ano de fabrico futuro
    try:
        autocarro2.set_ano_fabrico(date.today().year + 1)
    except ValueError as erro:
        print("Ano de fabrico futuro:", erro)

    # Teste de ano de fabrico antigo
    try:
        autocarro1.set_ano_fabrico(date.today().year - 31)
    except ValueError as erro:
        print("Ano de fabrico antigo:", erro)

    # Teste de estado vazio
    try:
        autocarro2.set_estado("")
    except ValueError as erro:
        print("Estado:", erro)

    # Teste de actualização para uma quilometragem inferior à actual
    try:
        autocarro1.atualizar_quilometragem(40000.0)
    except ValueError as erro:
        print("Actualização da quilometragem:", erro)

    # MÉTODOS OPERACIONAIS

    # Cadastro dos autocarros
    print("\n===== CADASTRO =====")
    print(autocarro1.cadastrar_autocarro())
    print(autocarro2.cadastrar_autocarro())

    # Edição de todos os atributos do primeiro autocarro
    print("\n===== EDIÇÃO =====")
    print(autocarro1.editar_autocarro(
        id_autocarro=3,
        numero_matricula="BG-90-12-EF",
        marca="Toyota",
        modelo="Hiace",
        cor="Branco",
        lotacao=35,
        kilometragem=46000.0,
        ano_fabrico=2021,
        estado="Em serviço"
    ))

    # Edição de alguns atributos do segundo autocarro
    print(autocarro2.editar_autocarro(
        lotacao=28,
        estado="Disponível"
    ))

    # Actualização da quilometragem dos autocarros
    print("\n===== ACTUALIZAÇÃO DA QUILOMETRAGEM =====")
    print(autocarro1.atualizar_quilometragem(48000.0))
    print(autocarro2.atualizar_quilometragem(65000.0))

    # Consulta dos dados após as alterações
    print("\n===== DADOS APÓS EDIÇÃO =====")
    print(autocarro1.consultar_autocarro())
    print(autocarro2.consultar_autocarro())

    # Eliminação dos autocarros
    print("\n===== ELIMINAÇÃO =====")
    print(autocarro1.eliminar_autocarro())
    print(autocarro2.eliminar_autocarro())

    # OBJECTOS DA CLASSE ABASTECIMENTO

    # Criação do primeiro objecto de abastecimento
    abastecimento1 = Abastecimento(
        1, date(2026, 12, 10), 300.00, 45000.0,
        50.0, "Gasóleo", "Sonangol"
    )

    # Criação do segundo objecto de abastecimento
    abastecimento2 = Abastecimento(
        2, date(2026, 12, 15), 350.00, 62000.0,
        40.0, "Gasolina", "Pumangol"
    )

    # REGISTO DOS ABASTECIMENTOS

    # Adiciona os abastecimentos ao histórico
    print("\n===== REGISTO DOS ABASTECIMENTOS =====")
    print(abastecimento1.registar_abastecimento())
    print(abastecimento2.registar_abastecimento())

    # TESTE DOS GETTERS

    # Obtém atributos específicos através dos getters
    print("\n===== GETTERS =====")
    print(abastecimento1.get_data_abastecimento(), abastecimento1.get_tipo_combustivel())
    print(abastecimento2.get_nome_posto_abast(), abastecimento2.get_custo_total())

    # TESTE DOS SETTERS

    # Altera o tipo de combustível e o nome do posto
    print("\n===== SETTERS =====")
    abastecimento1.set_tipo_combustivel("Gasolina")
    abastecimento2.set_nome_posto_abast("Sonangol")

    # Verifica os valores após as alterações
    print(abastecimento1.get_tipo_combustivel())
    print(abastecimento2.get_nome_posto_abast())

    # TESTE DAS VALIDAÇÕES

    print("\n===== VALIDAÇÕES =====")

    # Teste de ID negativo
    try:
        abastecimento1.set_id_abastecimento(-1)
    except ValueError as erro:
        print("ID:", erro)

    # Teste de data com tipo incorrecto
    try:
        abastecimento1.set_data_abastecimento("10/12/2026")
    except TypeError as erro:
        print("Data:", erro)

    # Teste de preço por litro negativo
    try:
        abastecimento2.set_preco_litro(-100)
    except ValueError as erro:
        print("Preço por litro:", erro)

    # Teste de quilometragem negativa
    try:
        abastecimento1.set_kilometragem(-500)
    except ValueError as erro:
        print("Quilometragem:", erro)

    # Teste de quantidade de litros igual a zero
    try:
        abastecimento2.set_litros(0)
    except ValueError as erro:
        print("Litros:", erro)

    # Teste de tipo de combustível vazio
    try:
        abastecimento1.set_tipo_combustivel("")
    except ValueError as erro:
        print("Tipo de combustível:", erro)

    # Teste de nome do posto vazio
    try:
        abastecimento2.set_nome_posto_abast("")
    except ValueError as erro:
        print("Nome do posto:", erro)

    # Teste de custo total negativo
    try:
        abastecimento1.set_custo_total(-100)
    except ValueError as erro:
        print("Custo total:", erro)

    # TESTE DOS MÉTODOS OPERACIONAIS

    # Consulta dos abastecimentos através dos respectivos IDs
    print("\n===== CONSULTA POR ID =====")
    print(Abastecimento.consultar_abastecimento(1))
    print(Abastecimento.consultar_abastecimento(2))

    # Edição de atributos do primeiro abastecimento
    print("\n===== EDIÇÃO =====")
    print(abastecimento1.editar_abastecimento(
        preco_litro=320.00,
        litros=55.0,
        tipo_combustivel="Gasóleo"
    ))

    # Edição de atributos do segundo abastecimento
    print(abastecimento2.editar_abastecimento(
        kilometragem=65000.0,
        nome_posto_abast="Pumangol Lobito"
    ))

    # CONSULTA DOS DADOS APÓS EDIÇÃO

    print("\n===== DADOS APÓS EDIÇÃO =====")
    print(abastecimento1)
    print(abastecimento2)

    # CONSULTA DO HISTÓRICO

    print("\n===== HISTÓRICO DE ABASTECIMENTOS =====")
    for abastecimento in Abastecimento.consultar_historico_abast():
        print(abastecimento)

    # IMPRESSÃO DOS FORMULÁRIOS

    print("\n===== FORMULÁRIOS =====")
    print(abastecimento1.imprimir_formulario_abast())
    print(abastecimento2.imprimir_formulario_abast())

    # OBJECTOS DA CLASSE MANUTENCAO

    # Criação do primeiro objecto de manutenção
    manutencao1 = Manutencao(
        1, date(2026, 12, 10), "Benguela",
        "Oficina Central", 25000.00, "Preventiva",
        date(2027, 3, 10), "Revisão geral do autocarro."
    )

    # Criação do segundo objecto de manutenção
    manutencao2 = Manutencao(
        2, date(2026, 12, 15), "Lobito",
        "Oficina AutoMais", 40000.00, "Correctiva",
        date(2027, 4, 15), "Substituição do sistema de travagem."
    )

    # REGISTO DAS MANUTENÇÕES

    # Adiciona as manutenções ao histórico
    print("\n===== REGISTO DAS MANUTENÇÕES =====")
    print(manutencao1.registar_manutencao())
    print(manutencao2.registar_manutencao())

    # CONSULTA E GETTERS

    # Consulta os dados completos das manutenções
    print("\n===== DADOS DAS MANUTENÇÕES =====")
    print(manutencao1)
    print(manutencao2)

    # Obtém atributos específicos através dos getters
    print("\n===== GETTERS =====")
    print(manutencao1.get_data_manutencao(), manutencao1.get_local_manutencao())
    print(manutencao2.get_nome_oficina(), manutencao2.get_custo())

    # TESTE DOS SETTERS

    # Altera o local da primeira manutenção e a oficina da segunda
    print("\n===== SETTERS =====")
    manutencao1.set_local_manutencao("Lobito")
    manutencao2.set_nome_oficina("Oficina Central")

    # Verifica os valores após as alterações
    print(manutencao1.get_local_manutencao())
    print(manutencao2.get_nome_oficina())

    # TESTE DAS VALIDAÇÕES

    print("\n===== VALIDAÇÕES =====")

    # Teste de ID negativo
    try:
        manutencao1.set_id_manutencao(-1)
    except ValueError as erro:
        print("ID:", erro)

    # Teste de data com tipo incorrecto
    try:
        manutencao1.set_data_manutencao("10/12/2026")
    except TypeError as erro:
        print("Data da manutenção:", erro)

    # Teste de local vazio
    try:
        manutencao1.set_local_manutencao("")
    except ValueError as erro:
        print("Local:", erro)

    # Teste de nome da oficina vazio
    try:
        manutencao2.set_nome_oficina("")
    except ValueError as erro:
        print("Nome da oficina:", erro)

    # Teste de custo negativo
    try:
        manutencao1.set_custo(-5000)
    except ValueError as erro:
        print("Custo:", erro)

    # Teste de tipo de manutenção vazio
    try:
        manutencao2.set_tipo_manutencao("")
    except ValueError as erro:
        print("Tipo de manutenção:", erro)

    # Teste de próxima revisão com tipo incorrecto
    try:
        manutencao1.set_prox_revisao("10/03/2027")
    except TypeError as erro:
        print("Próxima revisão:", erro)

    # Teste de descrição vazia
    try:
        manutencao2.set_descricao("")
    except ValueError as erro:
        print("Descrição:", erro)

    # MÉTODOS OPERACIONAIS

    # Consulta das manutenções através dos respectivos IDs
    print("\n===== CONSULTA POR ID =====")
    print(Manutencao.consultar_manutencao(1))
    print(Manutencao.consultar_manutencao(2))

    # Edição de todos os atributos da primeira manutenção
    print("\n===== EDIÇÃO =====")
    print(manutencao1.editar_manutencao(
        id_manutencao=3,
        data_manutencao=date(2026, 12, 20),
        local_manutencao="Benguela",
        nome_oficina="Oficina Nova",
        custo=30000.00,
        tipo_manutencao="Correctiva",
        prox_revisao=date(2027, 5, 20),
        descricao="Substituição de peças e revisão do motor."
    ))

    # Edição de alguns atributos da segunda manutenção
    print(manutencao2.editar_manutencao(
        custo=45000.00,
        descricao="Reparação e substituição de componentes do sistema de travagem.",
        prox_revisao=date(2027, 6, 15)
    ))

    # CONSULTA DOS DADOS APÓS EDIÇÃO

    print("\n===== DADOS APÓS EDIÇÃO =====")
    print(manutencao1)
    print(manutencao2)

    # IMPRESSÃO DOS FORMULÁRIOS

    print("\n===== FORMULÁRIOS =====")
    print(manutencao1.imprimir_formulario_manut())
    print(manutencao2.imprimir_formulario_manut())

    # CONSULTA DO HISTÓRICO

    print("\n===== HISTÓRICO DE MANUTENÇÕES =====")
    for manutencao in Manutencao.consultar_historico_manut():
        print(manutencao)

        # CRIAR OBJECTOS DA CLASSE INSTITUICAO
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

        # TESTAR O MÉTODO DE CADASTRO
        print("\n===== CADASTRO DAS INSTITUIÇÕES =====")
        print(instituicao1.cadastrar_instituicao())
        print(instituicao2.cadastrar_instituicao())

        # CONSULTAR E APRESENTAR OS DADOS DAS INSTITUIÇÕES
        print("\n===== DADOS DAS INSTITUIÇÕES =====")
        print(instituicao1)
        print(instituicao2)

        # TESTAR OS GETTERS
        print("\n===== TESTE DOS GETTERS =====")
        print("ID:", instituicao1.get_id_instituicao())
        print("Nome:", instituicao1.get_nome())
        print("Localização:", instituicao1.get_localizacao())
        print("Contacto:", instituicao1.get_contacto())
        print("NIF:", instituicao1.get_nif())
        print("Email:", instituicao1.get_email())

        print("ID:", instituicao2.get_id_instituicao())
        print("Nome:", instituicao2.get_nome())
        print("Localização:", instituicao2.get_localizacao())
        print("Contacto:", instituicao2.get_contacto())
        print("NIF:", instituicao2.get_nif())
        print("Email:", instituicao2.get_email())

        # TESTAR OS SETTERS
        print("\n===== TESTE DOS SETTERS =====")
        instituicao1.set_contacto("944000000")
        instituicao2.set_contacto("923000001")

        print("Novo contacto da instituição 1:", instituicao1.get_contacto())
        print("Novo contacto da instituição 2:", instituicao2.get_contacto())

        # TESTAR AS VALIDAÇÕES DOS SETTERS
        print("\n===== TESTE DAS VALIDAÇÕES =====")

        try:
            instituicao1.set_id_instituicao(-1)
        except ValueError as erro:
            print("ID:", erro)

        try:
            instituicao1.set_nome("")
        except ValueError as erro:
            print("Nome:", erro)

        try:
            instituicao1.set_localizacao("")
        except ValueError as erro:
            print("Localização:", erro)

        try:
            instituicao1.set_contacto("")
        except ValueError as erro:
            print("Contacto:", erro)

        try:
            instituicao1.set_nif("")
        except ValueError as erro:
            print("NIF:", erro)

        try:
            instituicao1.set_email("email_invalido")
        except ValueError as erro:
            print("Email:", erro)

        # TESTAR A EDIÇÃO DOS DADOS
        print("\n===== EDIÇÃO DAS INSTITUIÇÕES =====")
        print(instituicao1.editar_dados_instituicao(
            nome="ISPB",
            localizacao="Benguela, Angola"
        ))

        print(instituicao2.editar_dados_instituicao(
            nome="UKB",
            localizacao="Benguela, Angola"
        ))

        # CONSULTAR OS DADOS ACTUALIZADOS
        print("\n===== DADOS ACTUALIZADOS =====")
        print(instituicao1)
        print(instituicao2)

        # TESTAR O MÉTODO DE CONSULTA
        print("\n===== CONSULTA DAS INSTITUIÇÕES =====")
        print(instituicao1.consultar_instituicao())
        print(instituicao2.consultar_instituicao())


if __name__ == "__main__":
    main()
