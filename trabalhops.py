import sqlite3

clientes = []
pets = []
servicos = []

# Conectar ao banco de dados SQLite
conn = sqlite3.connect('petshop.db')
cursor = conn.cursor()

# Criar tabelas se não existirem
cursor.execute('''
CREATE TABLE IF NOT EXISTS clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    telefone TEXT NOT NULL
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS pets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    especie TEXT NOT NULL,
    raca TEXT NOT NULL,
    idade INTEGER NOT NULL,
    nome_dono TEXT NOT NULL
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS servicos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome_pet TEXT NOT NULL,
    tipo_servico TEXT NOT NULL,
    valor REAL NOT NULL
)
''')

conn.commit()

def cadastrar_cliente():
    nome = input("Digite o nome do cliente: ")
    telefone = input("Telefone: ")

    cliente = {
        'nome': nome,
        'telefone': telefone
    }

    clientes.append(cliente)
    print("Cliente cadastrado com sucesso!")

def cadastrar_pet():
    nome = input("Digite o nome do pet: ")
    especie = input("Espécie: ")
    raca = input("Raça: ")
    idade = input("Idade: ")
    nome_dono = input("Nome do dono: ")

    pet = {
        'nome': nome,
        'especie': especie,
        'raca': raca,
        'idade': idade,
        'nome_dono': nome_dono
    }

    pets.append(pet)
    print("Pet cadastrado com sucesso!")

def cadastrar_pet():
    nome = input("Digite o nome do pet: ")
    especie = input("Espécie: ")
    raca = input("Raça: ")
    idade = input("Idade: ")
    nome_dono = input("Nome do dono: ")

    pet = {
        'nome': nome,
        'especie': especie,
        'raca': raca,
        'idade': idade,
        'nome_dono': nome_dono
    }

    pets.append(pet)
    print("Pet cadastrado com sucesso!")

def listar_clientes():
    if not clientes:
        print("Nenhum cliente cadastrado.")
        return

    print("Lista de Clientes:")
    for cliente in clientes:
        print(f"Nome: {cliente['nome']}, Telefone: {cliente['telefone']}")

def listar_pets():
    if not pets:
        print("Nenhum pet cadastrado.")
        return

    print("Lista de Pets:")
    for pet in pets:
        print(f"Nome: {pet['nome']}, Espécie: {pet['especie']}, Raça: {pet['raca']}, Idade: {pet['idade']}, Nome do Dono: {pet['nome_dono']}")

def registrar_servico():
    nome_pet = input("Digite o nome do pet: ")
    tipo_servico = input("Tipo de serviço: ")
    valor = float(input("Valor do serviço: "))

    servico = {
        'nome_pet': nome_pet,
        'tipo_servico': tipo_servico,
        'valor': valor
    }

    servicos.append(servico)
    print("Serviço registrado com sucesso!")

def exibir_relatorio_servicos():
    if not servicos:
        print("Nenhum serviço registrado.")
        return
    total= 0
    for servico in servicos:
        print(f"Pet: {servico['nome_pet']}, Serviço: {servico['tipo_servico']}, Valor: R${servico['valor']:.2f}")
        total += servico['valor']

    print(f"Total de serviços: R${total:.2f}")

def buscar_pet():
    nome_busca = input("Digite o nome do pet que deseja buscar: ")
    for pet in pets:
        if pet['nome'] == nome_busca:
            print(f"Pet encontrado: {pet['nome']}, Espécie: {pet['especie']}, Raça: {pet['raca']}, Idade: {pet['idade']}, Nome do Dono: {pet['nome_dono']}")
            return
    print("Pet não encontrado.")

# MENU PRINCIPAL

while True:
    print ("========SISTEMA PETSHOP========")
    print("1. Cadastrar Cliente")
    print("2. Cadastrar Pet")
    print("3. Listar Clientes")
    print("4. Listar Pets")
    print("5. Registrar Serviço")
    print("6. Exibir Relatório de Serviços")
    print("7. Buscar Pet")
    print("0. Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_cliente()
    elif opcao == "2":
        cadastrar_pet()
    elif opcao == "3":
        listar_clientes()
    elif opcao == "4":
        listar_pets()
    elif opcao == "5":
        registrar_servico()
    elif opcao == "6":
        exibir_relatorio_servicos()
    elif opcao == "7":
        buscar_pet()
    elif opcao == "0":
        print("Saindo...")
        break
    else:
        print("Opção inválida. Tente novamente.")
