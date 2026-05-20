import sqlite3


def conectar():
    return sqlite3.connect('escola.db')


def menu_boletim():

    conexao = conectar()
    cursor = conexao.cursor()

    print('\n===== BOLETIM DO ALUNO =====')

    # ==========================
    # LISTAR ALUNOS
    # ==========================
    alunos = cursor.execute(
        'SELECT id, nome FROM alunos'
    ).fetchall()

    print('\n===== ALUNOS CADASTRADOS =====')

    for aluno in alunos:

        print(f'''
ID: {aluno[0]} | Nome: {aluno[1]}
''')

    # ==========================
    # PEDIR ID
    # ==========================
    aluno_id = input('\nDigite o ID do aluno: ')

    # ==========================
    # BUSCAR ALUNO
    # ==========================
    aluno = cursor.execute(
        'SELECT * FROM alunos WHERE id=?',
        (aluno_id,)
    ).fetchone()

    if aluno is None:

        print('Aluno não encontrado!')

    else:

        # ==========================
        # BUSCAR NOTAS
        # ==========================
        notas = cursor.execute('''
        SELECT disciplina, nota
        FROM notas
        WHERE aluno_id=?
        ''', (aluno_id,)).fetchall()

        print(f'''
========================
ALUNO: {aluno[1]}
CURSO: {aluno[3]}
========================
''')

        if len(notas) == 0:

            print('Nenhuma nota cadastrada!')

        else:

            soma = 0

            for nota in notas:

                print(f'''
Disciplina: {nota[0]}
Nota: {nota[1]}
''')

                soma += nota[1]

            # ==========================
            # MÉDIA
            # ==========================
            media = soma / len(notas)

            print('========================')
            print(f'MÉDIA FINAL: {media:.2f}')

            # ==========================
            # SITUAÇÃO
            # ==========================
            if media >= 7:

                print('SITUAÇÃO: APROVADO')

            else:

                print('SITUAÇÃO: REPROVADO')

            print('========================')

    conexao.close()