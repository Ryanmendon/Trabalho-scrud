from aluno import menu_aluno
from docente import menu_docente
from notas import menu_notas
from boletim import menu_boletim
from login import fazer_login


# ==========================
# LOGIN
# ==========================
acesso = fazer_login()


# ==========================
# MENU PRINCIPAL
# ==========================
if acesso:

    while True:

        print('\n=*=*=*=*= PORTAL ESCOLAR =*=*=*=*=')
        print('1 - Área do aluno')
        print('2 - Área do docente')
        print('3 - Área de notas')
        print('4 - Boletim do aluno')
        print('5 - Sair')

        opcao = input('Escolha: ')

        # ==========================
        # ALUNOS
        # ==========================
        if opcao == '1':
            menu_aluno()

        # ==========================
        # DOCENTES
        # ==========================
        elif opcao == '2':
            menu_docente()

        # ==========================
        # NOTAS
        # ==========================
        elif opcao == '3':
            menu_notas()

        # ==========================
        # BOLETIM
        # ==========================
        elif opcao == '4':
            menu_boletim()

        # ==========================
        # SAIR
        # ==========================
        elif opcao == '5':

            print('Sistema encerrado!')
            break

        else:
            print('Opção inválida!')