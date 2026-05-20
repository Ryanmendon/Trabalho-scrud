import sqlite3


def conectar():
    return sqlite3.connect('escola.db')


def menu_docente():

    while True:

        print('\n===== ÁREA DO DOCENTE =====')
        print('1 - Cadastrar docente')
        print('2 - Listar docentes')
        print('3 - Editar docente')
        print('4 - Excluir docente')
        print('5 - Voltar')

        opcao = input('Escolha: ')

        # ==========================
        # CADASTRAR
        # ==========================
        if opcao == '1':

            nome = input('Nome: ')
            email = input('Email: ')
            senha = input('Senha: ')
            cargo = input('Cargo: ')

            conexao = conectar()
            cursor = conexao.cursor()

            try:

                cursor.execute('''
                INSERT INTO docentes
                (nome, email, senha, cargo)
                VALUES (?, ?, ?, ?)
                ''', (
                    nome,
                    email,
                    senha,
                    cargo
                ))

                conexao.commit()

                print('Docente cadastrado com sucesso!')

            except:
                print('Erro: email já cadastrado!')

            finally:
                conexao.close()

        # ==========================
        # LISTAR
        # ==========================
        elif opcao == '2':

            conexao = conectar()
            cursor = conexao.cursor()

            docentes = cursor.execute(
                'SELECT * FROM docentes'
            ).fetchall()

            conexao.close()

            print('\n===== DOCENTES =====')

            for docente in docentes:
                print(f'''
========================
ID: {docente[0]}
Nome: {docente[1]}
Email: {docente[2]}
Cargo: {docente[4]}
========================
''')

        # ==========================
        # EDITAR
        # ==========================
        elif opcao == '3':

            id_docente = input('ID do docente: ')

            novo_nome = input('Novo nome: ')
            novo_cargo = input('Novo cargo: ')

            conexao = conectar()
            cursor = conexao.cursor()

            verificar = cursor.execute(
                'SELECT * FROM docentes WHERE id=?',
                (id_docente,)
            ).fetchone()

            if verificar is None:

                print('Docente não encontrado!')

            else:

                cursor.execute('''
                UPDATE docentes
                SET nome=?, cargo=?
                WHERE id=?
                ''', (
                    novo_nome,
                    novo_cargo,
                    id_docente
                ))

                conexao.commit()

                print('Docente atualizado!')

            conexao.close()

        # ==========================
        # EXCLUIR
        # ==========================
        elif opcao == '4':

            id_docente = input('ID do docente: ')

            conexao = conectar()
            cursor = conexao.cursor()

            verificar = cursor.execute(
                'SELECT * FROM docentes WHERE id=?',
                (id_docente,)
            ).fetchone()

            if verificar is None:

                print('Docente não encontrado!')

            else:

                cursor.execute(
                    'DELETE FROM docentes WHERE id=?',
                    (id_docente,)
                )

                conexao.commit()

                print('Docente removido!')

            conexao.close()

        # ==========================
        # VOLTAR
        # ==========================
        elif opcao == '5':
            break

        else:
            print('Opção inválida!')