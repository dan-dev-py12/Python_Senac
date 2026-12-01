import sqlite3


def criar_tabela():
    conexao = sqlite3.connect("tutorial.db")
    cursor = conexao.cursor()
    
    cursor.execute("""CREATE TABLE IF NOT EXISTS movie(title TEXT NOT NULL, year INTEGER NOT NULL, score REAL)""")
    print("Tabela Criada")
    conexao.commit()
    conexao.close()

def inserir_dados():
    conexao = sqlite3.connect("tutorial.db")
    cursor = conexao.cursor()

    cursor.execute("""
    INSERT INTO movie VALUES
        ('Monty Python and the Holy Grail', 1975, 8.2),
        ('And Now for Something Completely Different', 1971, 7.5)
    """)
    print("Dados Inseridos")
    conexao.commit()
    conexao.close()



criar_tabela()
inserir_dados()