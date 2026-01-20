import sqlite3
import re

# Conectar ao banco de dados
conexao = sqlite3.connect("banco_clientes.db")
cursor = conexao.cursor()

# Criar tabela de clientes
def criar_tabela():
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            tipo TEXT CHECK (tipo IN ('PF', 'PJ')) NOT NULL,
            cpf TEXT UNIQUE CHECK (LENGTH(cpf) = 11 OR cpf IS NULL),
            cnpj TEXT UNIQUE CHECK (LENGTH(cnpj) = 14 OR cnpj IS NULL)
        )
    """)
    conexao.commit()

# Função para limpar CPF e CNPJ (remover pontuações)
def limpar_documento(documento):
    return re.sub(r'\D', '', documento)  # Remove tudo que não for número

# Função para inserir clientes
def inserir_cliente(nome, tipo, cpf=None, cnpj=None):
    try:
        cpf = limpar_documento(cpf) if cpf else None
        cnpj = limpar_documento(cnpj) if cnpj else None

        # Valida CPF e CNPJ antes da inserção
        if tipo == "PF" and (not cpf or len(cpf) != 11):
            raise ValueError("CPF inválido! Deve conter 11 dígitos.")
        if tipo == "PJ" and (not cnpj or len(cnpj) != 14):
            raise ValueError("CNPJ inválido! Deve conter 14 dígitos.")

        # Inserindo no banco de dados
        cursor.execute("INSERT INTO clientes (nome, tipo, cpf, cnpj) VALUES (?, ?, ?, ?)", (nome, tipo, cpf, cnpj))
        conexao.commit()
        print(f"Cliente '{nome}' inserido com sucesso!")

    except sqlite3.IntegrityError:
        print(f"Erro: CPF ou CNPJ já cadastrado!")
    except ValueError as e:
        print(f"Erro de validação: {e}")

# Listar clientes
def listar_clientes():
    cursor.execute("SELECT id, nome, tipo, cpf, cnpj FROM clientes")
    clientes = cursor.fetchall()

    if not clientes:
        print("\n Não há clientes cadastrados.")
        return

    print("\n===== Lista de Clientes =====\n")
    
    print(" Pessoas Físicas:")
    for id, nome, tipo, cpf, cnpj in clientes:
        if tipo == "PF":
            print(f"ID: {id} | Nome: {nome} | CPF: {cpf}")

    print("\n Pessoas Jurídicas:")
    for id, nome, tipo, cpf, cnpj in clientes:
        if tipo == "PJ":
            print(f"ID: {id} | Nome: {nome} | CNPJ: {cnpj}")


# Criar a tabela
criar_tabela()

# Inserir clientes
inserir_cliente("Pedro Henrique", "PF", "124.697.457-01")
inserir_cliente("Telefônica", "PJ", None, "12.345.678/0001-23")
inserir_cliente("Luana Luz", "PF", "321.654.987-02")
inserir_cliente("Binance", "PJ", None, "32.165.487/0001-32")

# Listar clientes cadastrados
listar_clientes()


# Fechar conexão
conexao.close()

    