import sqlite3

# conectar ao banco
conexao = sqlite3.connect('escola.db')

# cursor
cursor = conexao.cursor()

# ==========================
# TABELA DE ALUNOS
# ==========================
cursor.execute('''
CREATE TABLE IF NOT EXISTS alunos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    matricula TEXT UNIQUE NOT NULL,
    curso TEXT NOT NULL,
    periodo TEXT NOT NULL,
    nascimento TEXT NOT NULL
)
''')

# ==========================
# TABELA DE DOCENTES
# ==========================
cursor.execute('''
CREATE TABLE IF NOT EXISTS docentes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    senha TEXT NOT NULL,
    cargo TEXT NOT NULL
)
''')

# ==========================
# TABELA DE NOTAS
# ==========================
cursor.execute('''
CREATE TABLE IF NOT EXISTS notas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    aluno_id INTEGER NOT NULL,
    disciplina TEXT NOT NULL,
    nota REAL NOT NULL,

    FOREIGN KEY (aluno_id)
    REFERENCES alunos(id)
)
''')

# salvar alterações
conexao.commit()

# fechar conexão
conexao.close()

print('Banco criado com sucesso!')