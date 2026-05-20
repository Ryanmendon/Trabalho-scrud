import sqlite3


def conectar():
    return sqlite3.connect('escola.db')


def fazer_login():

    print('\n===== LOGIN =====')

    email = input('Email: ')
    senha = input('Senha: ')

    conexao = conectar()
    cursor = conexao.cursor()

    usuario = cursor.execute('''
    SELECT * FROM docentes
    WHERE email=? AND senha=?
    ''', (
        email,
        senha
    )).fetchone()

    conexao.close()

    if usuario:

        print(f'\nBem-vindo, {usuario[1]}!')
        return True

    else:

        print('\nEmail ou senha incorretos!')
        return False