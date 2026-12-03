import sqlite3



def criar_tabela(nome_tabela):
    conexao = sqlite3.connect("banco.db")
    cursor = conexao.cursor()
    cursor.execute(f"""
        CREATE TABLE IF NOT EXISTS {nome_tabela} (
        id INTERGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        email TEXT,
        telefone TEXT);
    """,)
    print(f"Tabela {nome_tabela} criada! ")
    conexao.commit()
    conexao.close()

def inserir_info(nome, email, telefone):
    conexao = sqlite3.connect("banco.db")
    cursor = conexao.cursor()
    cursor.execute("""
        INSERT INTO clientes (nome, email, telefone) VALUES (?, ?, ?);
    """, (nome, email, telefone))
    print("Informações inseridas")
    conexao.commit()
    conexao.close()
    

while True:
    print("""ESCOLHA A OPERÇÃO:
        [1] Criar uma tabela
        [2] Inserir Informações
        [3] Fechar Programa
    """)
    esc = int(input("Sua Escolha aqui: "))
    if esc == 1:
        nome_tabela = str(input("Nome da tabela: "))
        criar_tabela(nome_tabela)
    elif esc == 2:
        inserir_info()
    elif esc == 3:
        break
    else:
        print("Escolha invalida!")






