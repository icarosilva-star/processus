
from armazenamento import carregar_processos


def listar_processos():

    processos = carregar_processos()

    if len(processos) == 0:
        print("Nenhum processo cadastrado.")

    else:
        print("========== PROCESSOS CADASTRADOS ==========")

        for processo in processos:
            print("Número:", processo[0])
            print("Cliente:", processo[1])
            print("Advogado:", processo[2])
            print("Status:", processo[3])   


