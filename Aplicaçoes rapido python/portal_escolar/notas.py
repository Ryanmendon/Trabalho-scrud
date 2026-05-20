import sqlite3


def conectar():
    return sqlite3.connect('escola.db')


def menu_notas():

    while True:

        print('\n===== ÁREA DE NOTAS =====')
        print('1 - Cadastrar nota')
        print('2 - Listar notas')
        print('3 - Editar nota')
        print('4 - Excluir nota')
        print('5 - Voltar')

        opcao = input('Escolha: ')

        # ==========================
        # CADASTRAR
        # ==========================
        if opcao == '1':

            aluno_id = input('ID do aluno: ')
            disciplina = input('Disciplina: ')
            nota = float(input('Nota: '))

            conexao = conectar()
            cursor = conexao.cursor()

            verificar = cursor.execute(
                'SELECT * FROM alunos WHERE id=?',
                (aluno_id,)
            ).fetchone()

            if verificar is None:

                print('Aluno não encontrado!')

            else:

                cursor.execute('''
                INSERT INTO notas
                (aluno_id, disciplina, nota)
                VALUES (?, ?, ?)
                ''', (
                    aluno_id,
                    disciplina,
                    nota
                ))

                conexao.commit()

                print('Nota cadastrada!')

            conexao.close()

        # ==========================
        # LISTAR
        # ==========================
        elif opcao == '2':

            conexao = conectar()
            cursor = conexao.cursor()

            notas = cursor.execute('''
            SELECT
                notas.id,
                alunos.nome,
                notas.disciplina,
                notas.nota
            FROM notas
            JOIN alunos
            ON notas.aluno_id = alunos.id
            ''').fetchall()

            conexao.close()

            print('\n===== NOTAS =====')

            for nota in notas:
                print(f'''
========================
ID NOTA: {nota[0]}
Aluno: {nota[1]}
Disciplina: {nota[2]}
Nota: {nota[3]}
========================
''')

        # ==========================
        # EDITAR
        # ==========================
        elif opcao == '3':

            id_nota = input('ID da nota: ')
            nova_nota = float(input('Nova nota: '))

            conexao = conectar()
            cursor = conexao.cursor()

            verificar = cursor.execute(
                'SELECT * FROM notas WHERE id=?',
                (id_nota,)
            ).fetchone()

            if verificar is None:

                print('Nota não encontrada!')

            else:

                cursor.execute('''
                UPDATE notas
                SET nota=?
                WHERE id=?
                ''', (
                    nova_nota,
                    id_nota
                ))

                conexao.commit()

                print('Nota atualizada!')

            conexao.close()

        # ==========================
        # EXCLUIR
        # ==========================
        elif opcao == '4':

            id_nota = input('ID da nota: ')

            conexao = conectar()
            cursor = conexao.cursor()

            verificar = cursor.execute(
                'SELECT * FROM notas WHERE id=?',
                (id_nota,)
            ).fetchone()

            if verificar is None:

                print('Nota não encontrada!')

            else:

                cursor.execute(
                    'DELETE FROM notas WHERE id=?',
                    (id_nota,)
                )

                conexao.commit()

                print('Nota removida!')

            conexao.close()

        # ==========================
        # VOLTAR
        # ==========================
        elif opcao == '5':
            break

        else:
            print('Opção inválida!')