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
        """, (nome, email, curso))
    print("Informacoes Inseridas")
    conexao.commit()
    conexao.close()

def atualizar_informacao(ID, curso):
    conexao = sqlite3.connect("alunos.db")
    cursor = conexao.cursor()
    cursor.execute("""UPDATE alunos SET curso = ? WHERE id == ?""", (curso, ID))
    print("Informacoes Atualizadas")
    conexao.commit()
    conexao.close()

def deletar_informacao(id):
    conexao = sqlite3.connect("alunos.db")
    cursor = conexao.cursor()
    cursor.execute('DELETE FROM nome_da_tabela WHERE id = (?);',(id))
    print("Informação Deletada")
    conexao.commit()
    conexao.close()

def exibir_informacoes():
    conexao = sqlite3.connect("meu_banco.db")
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM nome_da_tabela")

    for linha in cursor.fetchall():
        print(linha) 
  
    conexao.close()

criar_tabela()
inserir_informacao("Heloisa", "helomitinho@example.com", "Dev Mobile") 
exibir_informacoes()
#atualizar_informacao(2, "Dev Web")
#deletar_informacao(1)