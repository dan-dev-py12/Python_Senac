import sqlite3

def criar_tabela():
    conexao = sqlite3.connect("alunos.db")
    cursor = conexao.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alunos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT NOT NULL,
            curso TEXT      
                   )""")
    print("Tabela Criada")
    conexao.commit()
    conexao.close()


def inserir_informacao(nome, email, curso):
    conexao = sqlite3.connect("alunos.db")
    cursor = conexao.cursor()
    cursor.execute("""
        INSERT INTO alunos (nome, email, curso)
        VALUES (?, ?, ?)
    """(nome, email, curso))
    conexao.commit()
    conexao.close()

def atualizar_informacao():
    conexao = sqlite3.connect("alunos.db")
    cursor = conexao.cursor()
    cursor.execute("""UPDATE alunos SET cursor = 'Dev Web' """)
    conexao.commit()
    conexao.close()

def deletar_informacao():
    pass

criar_tabela()