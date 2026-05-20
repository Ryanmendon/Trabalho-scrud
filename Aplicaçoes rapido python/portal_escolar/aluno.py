import sqlite3


def conectar():
    return sqlite3.connect('escola.db')


def menu_aluno():

    while True:

        print('\n===== ÁREA DO ALUNO =====')
        print('1 - Cadastrar aluno')
        print('2 - Listar alunos')
        print('3 - Editar aluno')
        print('4 - Excluir aluno')
        print('5 - Voltar')

        opcao = input('Escolha: ')

        # ==========================
        # CADASTRAR
        # ==========================
        if opcao == '1':

            nome = input('Nome: ')
            matricula = input('Matrícula: ')
            curso = input('Curso: ')
            periodo = input('Período: ')
            nascimento = input('Nascimento: ')

            conexao = conectar()
            cursor = conexao.cursor()

            try:

                cursor.execute('''
                INSERT INTO alunos
                (nome, matricula, curso, periodo, nascimento)
                VALUES (?, ?, ?, ?, ?)
                ''', (
                    nome,
                    matricula,
                    curso,
                    periodo,
                    nascimento
                ))

                conexao.commit()

                print('Aluno cadastrado com sucesso!')

            except:
                print('Erro: matrícula já cadastrada!')

            finally:
                conexao.close()

        # ==========================
        # LISTAR
        # ==========================
        elif opcao == '2':

            conexao = conectar()
            cursor = conexao.cursor()

            alunos = cursor.execute(
                'SELECT * FROM alunos'
            ).fetchall()

            conexao.close()

            print('\n===== ALUNOS =====')

            for aluno in alunos:
                print(f'''
========================
ID: {aluno[0]}
Nome: {aluno[1]}
Matrícula: {aluno[2]}
Curso: {aluno[3]}
Período: {aluno[4]}
Nascimento: {aluno[5]}
========================
''')

        # ==========================
        # EDITAR
        # ==========================
        elif opcao == '3':

            id_aluno = input('ID do aluno: ')

            novo_nome = input('Novo nome: ')
            novo_curso = input('Novo curso: ')
            novo_periodo = input('Novo período: ')

            conexao = conectar()
            cursor = conexao.cursor()

            verificar = cursor.execute(
                'SELECT * FROM alunos WHERE id=?',
                (id_aluno,)
            ).fetchone()

            if verificar is None:

                print('Aluno não encontrado!')

            else:

                cursor.execute('''
                UPDATE alunos
                SET nome=?, curso=?, periodo=?
                WHERE id=?
                ''', (
                    novo_nome,
                    novo_curso,
                    novo_periodo,
                    id_aluno
                ))

                conexao.commit()

                print('Aluno atualizado!')

            conexao.close()

        # ==========================
        # EXCLUIR
        # ==========================
        elif opcao == '4':

            id_aluno = input('ID do aluno: ')

            conexao = conectar()
            cursor = conexao.cursor()

            verificar = cursor.execute(
                'SELECT * FROM alunos WHERE id=?',
                (id_aluno,)
            ).fetchone()

            if verificar is None:

                print('Aluno não encontrado!')

            else:

                cursor.execute(
                    'DELETE FROM alunos WHERE id=?',
                    (id_aluno,)
                )

                conexao.commit()

                print('Aluno removido!')

            conexao.close()

        # ==========================
        # VOLTAR
        # ==========================
        elif opcao == '5':
            break

        else:
            print('Opção inválida!')