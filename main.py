import os
import psycopg
from dotenv import load_dotenv


load_dotenv()


def conectar():
    conexao = psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        sslmode=os.getenv("DB_SSLMODE")
    )

    return conexao


def testar_conexao():
    try:
        conexao = conectar()
        print("Conexão realizada com sucesso!")
        conexao.close()
    except Exception as erro:
        print("Erro ao conectar no banco:")
        print(erro)


def cadastrar_cliente(nome):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        INSERT INTO clientes (nome)
        VALUES (%s);
    """, (nome,))

    conexao.commit()
    cursor.close()
    conexao.close()

    print("Cliente cadastrado com sucesso.")

def processo_cadastrar_cliente():
    nome = input("Digite o nome do cliente: ")

    cadastrar_cliente(nome)

def buscar_clientes(nome=None):
    conexao = conectar()
    cursor = conexao.cursor()

    if nome is None or nome == "":
        cursor.execute("""
            SELECT id, nome
            FROM clientes
            ORDER BY nome desc;
        """)
    else:
        cursor.execute("""
            SELECT id, nome
            FROM clientes
            WHERE nome ILIKE %s
            ORDER BY id;
        """, (f"%{nome}%",))

    clientes = cursor.fetchall()

    cursor.close()
    conexao.close()

    return clientes

def processo_listar_clientes():
    nome = input("Digite parte do nome do cliente ou pressione ENTER para listar todos: ")

    clientes = buscar_clientes(nome)

    print("\n--- Clientes cadastrados ---")

    if len(clientes) == 0:
        print("Nenhum cliente encontrado.")
        return

    for cliente in clientes:
        print(f"{cliente[0]} - {cliente[1]}")

def cadastrar_produto(nome, valor_sugerido):
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        INSERT INTO produtos (nome, valor_sugerido)
        VALUES (%s, %s);
    """, (nome, valor_sugerido))

    conexao.commit()
    cursor.close()
    conexao.close()

    print("Produto cadastrado com sucesso.")

def processo_cadastrar_produto():
    nome = input("Digite o nome do produto: ")
    valor_sugerido = float(input("Digite o valor sugerido: "))

    cadastrar_produto(nome, valor_sugerido)

def buscar_produtos(nome=None, valor_maximo=None):
    conexao = conectar()
    cursor = conexao.cursor()

    if valor_maximo is not None:
        cursor.execute("""
            SELECT id, nome, valor_sugerido
            FROM produtos
            WHERE valor_sugerido <= %s
            ORDER BY id;
        """, (valor_maximo,))
    elif nome is None or nome == "":
        cursor.execute("""
            SELECT id, nome, valor_sugerido
            FROM produtos
            ORDER BY id;
        """)
    else:
        cursor.execute("""
            SELECT id, nome, valor_sugerido
            FROM produtos
            WHERE nome ILIKE %s
            ORDER BY id;
        """, (f"%{nome}%",))

    produtos = cursor.fetchall()

    cursor.close()
    conexao.close()

    return produtos

def processo_listar_produtos():
    valor = input(
        "Digite o valor máximo ou pressione ENTER para listar todos: "
    )

    if valor == "":
        produtos = buscar_produtos()
    else:
        produtos = buscar_produtos(valor_maximo=float(valor))

    print("\n--- Produtos cadastrados ---")

    if len(produtos) == 0:
        print("Nenhum produto encontrado.")
        return

    for produto in produtos:
        print(f"{produto[0]} - {produto[1]} - R$ {produto[2]}")
def menu():
    while True:
        print("\n=== Sistema da Lanchonete ===")
        print("1 - Cadastrar cliente")
        print("2 - Listar ou buscar clientes")
        print("3 - Cadastrar produto")
        print("4 - Listar ou buscar produtos")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            processo_cadastrar_cliente()

        elif opcao == "2":
            processo_listar_clientes()

        elif opcao == "3":
            processo_cadastrar_produto()

        elif opcao == "4":
            processo_listar_produtos()

        elif opcao == "0":
            print("Encerrando o sistema...")
            break

        else:
            print("Opção inválida.")

menu()