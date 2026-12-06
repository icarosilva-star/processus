
from cadastro_consulta import cadastrar_processo, consultar_processo

from listagem import listar_processos, visualizar_detalhes, filtrar_processos

from edicao import editar_processo, atualizar_andamento

from controle import alterar_status, excluir_processo


def menu_principal():

    while True:

        print("================================")
        print("          PROCESSUS")
        print("================================")

        print("1 - Cadastrar processo")
        print("2 - Consultar processo")
        print("3 - Listar processos")
        print("4 - Visualizar detalhes")
        print("5 - Editar processo")
        print("6 - Atualizar andamento")
        print("7 - Alterar status")
        print("8 - Excluir processo")
        print("9 - Filtrar processos")
        print("0 - Sair")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            cadastrar_processo()

        elif opcao == "2":
            consultar_processo()

        elif opcao == "3":
            listar_processos()

        elif opcao == "4":
            numero = input("Informe o número do processo: ").strip()
            visualizar_detalhes(numero)

        elif opcao == "5":
            editar_processo()

        elif opcao == "6":
            atualizar_andamento()

        elif opcao == "7":
            alterar_status()

        elif opcao == "8":
            excluir_processo()

        elif opcao == "9":
            status = input("Informe o status para filtrar: ").strip()
            filtrar_processos(status)

        elif opcao == "0":
            print("Encerrando o Processus...")
            break

        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    menu_principal()
