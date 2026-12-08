import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
#Transforma esse caminho em um caminho absoluto
#Pega somente o diretório onde está o main.py, retirando o nome do arquivo.
CAMINHO_BANCO = os.path.join(BASE_DIR, "alunos.db")
#Junta o diretório com o nome do banco de dados.

def criar_tabela():
    conexao = sqlite3.connect(CAMINHO_BANCO)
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
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    
    
    cursor.execute("""
        INSERT INTO alunos (nome, email, curso)
        VALUES (?, ?, ?)
        """, (nome, email, curso))
    print("Informacoes Inseridas")
    conexao.commit()
    conexao.close()

def atualizar_curso(ID, curso):
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    
    
    cursor.execute("""UPDATE alunos SET curso = ? WHERE id == ?""", (curso, ID))
    print("Informacoes Atualizadas")
    conexao.commit()
    conexao.close()

def deletar_informacao(id):
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    cursor.execute("DELETE FROM alunos WHERE id = ?", (id,))
    print("Informação Deletada")
    conexao.commit()
    conexao.close()

def exibir_informacoes():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM alunos")
    alunos = cursor.fetchall()
    for aluno in alunos:
        print(f"ID: {aluno[0]}, Nome: {aluno[1]}, Email: {aluno[2]}, Curso: {aluno[3]}")
        print("-" * 90)
    conexao.close()

def buscar_aluno(id):
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM alunos WHERE id = ?", (id,))
    aluno = cursor.fetchone()
    if aluno:
        print(f"ID: {aluno[0]}, Nome: {aluno[1]}, Email: {aluno[2]}, Curso: {aluno[3]}")
    else:
        print("Aluno não encontrado.")
    conexao.close()

def buscar_por_nome(nome):
    cont = 0
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM alunos WHERE nome LIKE ?",(f"%{nome}%",))
    alunos = cursor.fetchall()
    for aluno in alunos:
        print(f"ID: {aluno[0]}, Nome: {aluno[1]}, Email: {aluno[2]}, Curso: {aluno[3]}")
        print("-" * 90)
        cont += 1
    if not alunos:
        print("Nenhum aluno encontrado com esse nome.")
    print(f"Total de alunos encontrados: {cont}")
    conexao.close()

def buscar_por_curso(curso):
    cont = 0
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM alunos WHERE curso LIKE ?",(f"%{curso}%",))
    alunos = cursor.fetchall()
    for aluno in alunos:
        print(f"ID: {aluno[0]} | Nome: {aluno[1]} | Email: {aluno[2]} | Curso: {aluno[3]}")
        cont += 1
    if not alunos:
        print("Nenhum aluno encontrado nesse curso.")
    print(f"Total de alunos encontrados: {cont}")
    conexao.close()

def ordenar_alunos():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM alunos ORDER BY nome ASC")
    alunos = cursor.fetchall()
    for aluno in alunos:
        print(f"ID: {aluno[0]} | Nome: {aluno[1]} | Email: {aluno[2]} | Curso: {aluno[3]}")
        print("-" * 90)
    if not alunos:
        print("Nenhum aluno encontrado.")
    conexao.close()

def listar_cursos():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    cursor.execute("SELECT DISTINCT curso FROM alunos")
    cursos = cursor.fetchall()
    print("----- Cursos Disponíveis -----")
    for curso in cursos:
        print(f"Curso: {curso[0]}")
    conexao.close()

def contar_alunos():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    cursor.execute("SELECT COUNT(*) FROM alunos")
    total_alunos = cursor.fetchall()
    for aluno in total_alunos:
        print(f" Total de alunos cadastrados: {aluno[0]}")
    if not total_alunos:
        print("Nenhum aluno cadastrado!")
    conexao.close()

def contar_alunos_por_curso():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    cursor.execute("SELECT curso, COUNT(*) FROM alunos GROUP BY curso")
    resultados = cursor.fetchall()
    total_alunos = sum(quantidade for _, quantidade in resultados)
    print(f"Total de alunos cadastrados: {total_alunos}")
    for curso, quantidade in resultados:
        print(f"{curso} : {quantidade} alunos")
    conexao.close()

def atualizar_email(ID, email):
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    cursor.execute("UPDATE alunos SET email = ? WHERE id = ?",(email, ID))
    conexao.commit()
    if cursor.rowcount == 0:
        print("aluno nao encontrado.")
    else:
        print("Email atualizado com sucesso!!")

def deletar_por_curso(curso):
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    cursor.execute("DELETE FROM alunos WHERE curso = ?", (curso,))
    registros_excluidos = cursor.rowcount
    print(f"{registros_excluidos} registros foram excluidos do curso: {curso}.")
    conexao.commit()
    conexao.close()

def verificar_email(email):
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM alunos WHERE email = ?", (email,))
    aluno = cursor.fetchone()
    if aluno:
        return True
    else:
        return False

def gerar_relatorio():
    conexao = sqlite3.connect(CAMINHO_BANCO)
    cursor = conexao.cursor()

    # Quantidade total de alunos
    cursor.execute("SELECT COUNT(*) FROM alunos")
    total_alunos = cursor.fetchone()[0]

    # Quantidade de cursos diferentes
    cursor.execute("SELECT COUNT(DISTINCT curso) FROM alunos")
    total_cursos = cursor.fetchone()[0]

    # Curso com maior número de alunos
    cursor.execute("SELECT curso, COUNT(*) as quantidade FROM alunos GROUP BY curso ORDER BY quantidade DESC LIMIT 1")
    curso_mais_alunos = cursor.fetchone()

    # Quantidade de alunos por curso
    cursor.execute("SELECT curso, COUNT(*) as quantidade FROM alunos GROUP BY curso")
    alunos_por_curso = cursor.fetchall()

    print(f"Quantidade total de alunos: {total_alunos}")
    print(f"Quantidade de cursos diferentes: {total_cursos}")
    
    if curso_mais_alunos:
        print(f"Curso com maior número de alunos: {curso_mais_alunos[0]} ({curso_mais_alunos[1]} alunos)")
    
    print("Quantidade de alunos por curso:")
    for curso, quantidade in alunos_por_curso:
        print(f"{curso}: {quantidade} alunos")

    conexao.close()
"""
11. Relatório de alunos
Desafio

Crie gerar_relatorio().

O relatório deverá mostrar:
- Quantidade total de alunos.
- Quantidade de cursos diferentes.
- Curso com maior número de alunos.
- Quantidade de alunos por curs
"""



#criar_tabela()
#atualizar_informacao(2, "Dev Web")
#exibir_informacoes()
#buscar_por_nome("Dan")
#buscar_por_curso("Dev")
#ordenar_alunos()
#listar_cursos()
#contar_alunos()
#contar_alunos_por_curso()
#atualizar_email(1, "vitor1206@gmail.com")
#deletar_por_curso("Teste")
#res = verificar_email("vitor1206@gmail.com")
#print(res)
gerar_relatorio()














"""
inserir_informacao("João", "joão12@gmail.com", "Teste")
inserir_informacao("Maria", "maria@gmail.com", "Teste")
inserir_informacao("Fernando", "fernando@gmail.com", "Teste")
inserir_informacao("Fernanda", "fernanda@gmail.com", "Teste")
inserir_informacao("Joana", "joana@gmail.com", "Teste")
inserir_informacao("Joaquim", "joaquim@gmail.com", "Teste")
inserir_informacao("João", "joão12@gmail.com", "Design")
inserir_informacao("Maria", "maria@gmail.com", "Design")
inserir_informacao("Fernando", "fernando@gmail.com", "Design")
inserir_informacao("Fernanda", "fernanda@gmail.com", "Design")
inserir_informacao("Joana", "joana@gmail.com", "Design")
inserir_informacao("Joaquim", "joaquim@gmail.com", "Design")
inserir_informacao("James", "james@gmail.com", "Design")
inserir_informacao("Pedro", "pedro@gmail.com", "Design")
inserir_informacao("Maria Clara", "mariaclara@gmail.com", "Design")
inserir_informacao("Maria Luiza", "marialuiza@gmail.com", "Design")
inserir_informacao("Maria Heloisa", "mariaheloisa@gmail.com", "Design")
inserir_informacao("Maria Eduarda", "mariaeduarda@gmail.com", "Design")
inserir_informacao("Mariana", "mariana@gmail.com", "Design")
inserir_informacao("Maria Julia", "mariajulia@gmail.com", "Design")
inserir_informacao("Maria Jose", "mariacose@gmail.com", "Design")


inserir_informacao("Eduarda", "eduarda@gmail.com", "Dev Web")
inserir_informacao("Clara", "clara@gmail.com", "Dev Web")
inserir_informacao("Joana Borges", "joanaborges@gmail.com", "Dev Web")
inserir_informacao("Paula Borges", "paulaborges@gmail.com", "Dev Web")
inserir_informacao("Verity Silva", "veritysilva@gmail.com", "Dev Web")
inserir_informacao("Juliana", "juliana@gmail.com", "Dev Web")
inserir_informacao("Isabelle Cristina", "isabellecristina@gmail.com", "Dev Web")
inserir_informacao("Anne Karoline", "annekaroline@gmail.com", "Dev Web")
inserir_informacao("Anne Beatriz", "annebeatriz@gmail.com", "Dev Web")
inserir_informacao("Arthur Vinicius", "arthurvinicius@gmail.com", "Dev Web")
inserir_informacao("Rikelmy Cavalcante", "rikelmycavalcante@gmail.com", "Dev Web")
inserir_informacao("Eduarda Gomes", "eduardagomes@gmail.com", "Dev Web")


inserir_informacao("Mateus Cavalcante", "mateuscavalcante@gmail.com", "Jovem Aprendiz")
inserir_informacao("Daniel Kennedy", "danielkennedy@gmail.com", "Jovem Aprendiz")
inserir_informacao("Carlos Daniel", "carlosdaniel@gmail.com", "Jovem Aprendiz")
inserir_informacao("Joaquim Gomes", "joaquimgomes@gmail.com", "Jovem Aprendiz")
inserir_informacao("João Augusto", "joaoaugusto@gmail.com", "Jovem Aprendiz")
inserir_informacao("João Teles", "joãoteles@gmail.com", "Jovem Aprendiz")
inserir_informacao("Eduarda Teles", "eduardateles@gmail.com", "Jovem Aprendiz")



inserir_informacao("Eduarda Borges", "eduardaborges@gmail.com", "Dev de Sistemas")
inserir_informacao("Felipe Gabriel", "felipegabriel@gmail.com", "Dev de Sistemas")
inserir_informacao("João Gabriel", "joãogabriel@gmail.com", "Dev de Sistemas")
inserir_informacao("Danielle Silva", "daniellesilva@gmail.com", "Dev de Sistemas")
inserir_informacao("Danielle Gomes", "daniellegomes@gmail.com", "Dev de Sistemas")
inserir_informacao("Danielle Borges", "danielleborges@gmail.com", "Dev de Sistemas")
inserir_informacao("Danielle Vitoria", "daniellevitoria@gmail.com", "Dev de Sistemas")
inserir_informacao("Maria Vitória", "mariavitória@gmail.com", "Dev de Sistemas")
inserir_informacao("Gabriela Vitória", "gabrielavitória@gmail.com", "Dev de Sistemas")
inserir_informacao("Edival Barbosa", "edivalbarbosa@gmail.com", "Dev de Sistemas")
inserir_informacao("Pedro Henrique", "pedrohenrique@gmail.com", "Dev de Sistemas")
inserir_informacao("Helio Valter", "heliovalter@gmail.com", "Dev de Sistemas")
inserir_informacao("Maria Barbosa", "mariabarbosa@gmail.com", "Dev de Sistemas")
inserir_informacao("Adriana Barbosa", "adrianabarbosa@gmail.com", "Dev de Sistemas")
inserir_informacao("Samuel Barbosa", "samuelbarbosa@gmail.com", "Dev de Sistemas")


inserir_informacao("Dunya Carla", "dunyacarla@gmail.com", "Corte e Costura")
inserir_informacao("Claudia Cavalcante", "claudiacavalcante@gmail.com", "Corte e Costura")
inserir_informacao("Vitor Hock", "vitorhock@gmail.com", "Corte e Costura")
inserir_informacao("Adreza Santos", "adrezasantos@gmail.com", "Corte e Costura")
inserir_informacao("Joana Darque", "joanadarque@gmail.com", "Corte e Costura")
inserir_informacao("Collen Hoover", "collenhoover@gmail.com", "Corte e Costura")
inserir_informacao("Jane Doe", "janedoe@gmail.com", "Corte e Costura")
inserir_informacao("Arbert Ainsten", "arbertainsten@gmail.com", "Corte e Costura")
inserir_informacao("Nicolas tesla", "nicolastesla@gmail.com", "Corte e Costura")
inserir_informacao("Dom. Pedro i", "dompedroi@gmail.com", "Corte e Costura")
inserir_informacao("Dom. Pedro ii", "dompedroii@gmail.com", "Corte e Costura")
inserir_informacao("Dom. Pedro iii", "dompedroiii@gmail.com", "Corte e Costura")
inserir_informacao("Dom. Pedro iv", "dompedroiv@gmail.com", "Corte e Costura")
inserir_informacao("Dom. Pedro v", "dompedrov@gmail.com", "Corte e Costura")
inserir_informacao("Lady Baggy", "ladybaggy@gmail.com", "Corte e Costura")
inserir_informacao("Cat Noir", "catnoir@gmail.com", "Corte e Costura")


inserir_informacao("Nadia Chamak", "nadiachamak@gmail.com", "Redes de Computadores")
inserir_informacao("Cloe Borjoa", "cloeborjoa@gmail.com", "Redes de Computadores")
inserir_informacao("Júlio César", "juliocesar@gmail.com", "Redes de Computadores")
inserir_informacao("Marcelo Santos", "marcelosantos@gmail.com", "Redes de Computadores")
inserir_informacao("Carlos Silva", "carlossilva@gmail.com", "Redes de Computadores")
inserir_informacao("John Doe", "johndoe@gmail.com", "Redes de Computadores")
inserir_informacao("Joni Doe", "jonidoe@gmail.com", "Redes de Computadores")
inserir_informacao("Jim Beam", "jimbeam@gmail.com", "Redes de Computadores")
inserir_informacao("Jose Claudio", "joseclaudio@gmail.com", "Redes de Computadores")
"""