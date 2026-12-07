import sqlite3
import os
import math

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
#Transforma esse caminho em um caminho absoluto
#Pega somente o diretório onde está o main.py, retirando o nome do arquivo.
CAMINHO_BANCO = os.path.join(BASE_DIR, "estoque.db")

def criar_banco():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produtos (
          id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT NOT NULL, 
          categoria TEXT NOT NULL,
          preco REAL NOT NULL CHECK(preco > 0), quantidade INTEGER NOT NULL CHECK(quantidade >= 0)) 
    """)
    print('Tabela Criada')
    conexao.commit()
    conexao.close()


def cadastrar_produto():

    nome = input("Nome do produto: ").strip()
    categoria = input("Categoria: ").strip()

    if nome == "" or categoria == "":
        print("Nome e categoria são obrigatórios!")
        return

    try:
        preco = float(input("Preço: R$ "))
        quantidade = int(input("Quantidade: "))
    except ValueError:
        print("Informe valores numéricos válidos!")
        return

    # Validação das regras de negócio
    if not math.isfinite(preco) or preco <= 0:
        print("O preço deve ser positivo e finito!")
        return

    if quantidade < 0:
        print("A quantidade não pode ser negativa!")
        return

    # Conexão com o banco de dados
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()

    # Inserção do produto
    cursor.execute("""
        INSERT INTO produtos
        (nome, categoria, preco, quantidade)
        VALUES (?, ?, ?, ?)
    """, (nome, categoria, preco, quantidade))

    # Salva as alterações
    conexao.commit()

    # Fecha a conexão
    conexao.close()

    print("Produto cadastrado com sucesso!")


def listar_produto():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM produtos ORDER BY nome")

    resultados = cursor.fetchall()

    if resultados:
        for linha in resultados:
            print(f"""
            ID: {linha[0]}
            Nome: {linha[1]}
            Categoria: {linha[2]}
            Preço: R$ {linha[3]}
            Quantidade: {linha[4]}
            """)

            if linha[4] < 5:
                print("ATENÇÃO: Estoque baixo!")

    else:
        print("Nenhum produto cadastrado!")

    conexao.close()



def buscar_produto():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()

    print("1 - Buscar por ID")
    print("2 - Buscar por nome")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        id = int(input("Qual o ID do produto? "))

        cursor.execute("""
            SELECT * FROM produtos WHERE id = ?
        """, (id,))

        resultado = cursor.fetchone()

        if resultado:
            print(resultado)
        else:
            print("Produto não encontrado!")

    elif opcao == "2":
        nome = input("Qual o nome do produto? ")

        cursor.execute("""
            SELECT * FROM produtos WHERE nome LIKE ?
        """, ('%' + nome + '%',))

        resultados = cursor.fetchall()

        if resultados:
            for produto in resultados:
                print(produto)
        else:
            print("Nenhum produto encontrado!")

    else:
        print("Opção inválida!")

    conexao.close()


def atualizar_produto():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()

    id = int(input("Qual o ID do produto que deseja atualizar? "))

    cursor.execute("SELECT * FROM produtos WHERE id = ?", (id,))

    produto = cursor.fetchone()

    if produto:
        print("\n===== DADOS ATUAIS =====")
        print(f"ID: {produto[0]}")
        print(f"Nome: {produto[1]}")
        print(f"Categoria: {produto[2]}")
        print(f"Preço: R$ {produto[3]}")
        print(f"Quantidade: {produto[4]}")

        novo_preco = float(input("\nDigite o novo preço: "))
        nova_quantidade = int(input("Digite a nova quantidade: "))

        if novo_preco > 0 and nova_quantidade >= 0:

            cursor.execute("""
                UPDATE produtos
                SET preco = ?, quantidade = ?
                WHERE id = ?
            """, (novo_preco, nova_quantidade, id))

            conexao.commit()

            print("Produto atualizado com sucesso!")

        else:
            print("Preço ou quantidade inválidos!")

    else:
        print("Produto não encontrado!")

    conexao.close()


def excluir_produto():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()

    id = int(input("Qual o ID do produto que deseja excluir? "))

    cursor.execute("SELECT * FROM produtos WHERE id = ?", (id,))

    produto = cursor.fetchone()

    if produto:
        print("\n===== PRODUTO ENCONTRADO =====")
        print(f"ID: {produto[0]}")
        print(f"Nome: {produto[1]}")
        print(f"Categoria: {produto[2]}")
        print(f"Preço: R$ {produto[3]}")
        print(f"Quantidade: {produto[4]}")

        confirmacao = input("\nDeseja realmente excluir? (S/N): ").upper()

        if confirmacao == "S":
            cursor.execute("DELETE FROM produtos WHERE id = ?", (id,))
            conexao.commit()

            print("Produto excluído com sucesso!")

        elif confirmacao == "N":
            print("Exclusão cancelada!")

        else:
            print("Opção inválida! Exclusão cancelada.")

    else:
        print("Produto não encontrado!")

    conexao.close()


def estoque_baixo():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM produtos WHERE quantidade < 5")

    resultados = cursor.fetchall()

    if resultados:
        print("\n===== PRODUTOS COM ESTOQUE BAIXO =====")

        for produto in resultados:
            print(f"""
            ID: {produto[0]}
            Nome: {produto[1]}
            Categoria: {produto[2]}
            Preço: R$ {produto[3]}
            Quantidade: {produto[4]}
            """)

    else:
        print("Não existem produtos com estoque baixo!")

    conexao.close()


def menu():

    while True:
        print("""
        ===== SISTEMA DE PRODUTOS =====

        1 - Cadastrar produto
        2 - Listar produtos
        3 - Buscar produto
        4 - Atualizar produto
        5 - Excluir produto
        6 - Consultar estoque baixo
        0 - Sair

        ==============================
        """)

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_produto()

        elif opcao == "2":
            listar_produto()

        elif opcao == "3":
            buscar_produto()

        elif opcao == "4":
            atualizar_produto()

        elif opcao == "5":
            excluir_produto()

        elif opcao == "6":
            estoque_baixo()

        elif opcao == "0":
            print("Encerrando o sistema...")
            break

        else:
            print("Opção inválida! Tente novamente.")

#criar_banco()
#cadastrar_produto()
listar_produto()
#buscar_produto()
#atualizar_produto()
#excluir_produto()
#estoque_baixo()
#menu()
