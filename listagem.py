
from armazenamento import carregar_processos

def listar_processos():

    processos = carregar_processos()

    if len(processos) == 0:
        print("Nenhum processo cadastrado.")
    else:
        print("\n========== PROCESSOS CADASTRADOS ==========")
        for processo in processos:
            print("--------------------------------")
            print("Número:", processo[0])
            print("Cliente:", processo[1])
            print("Advogado:", processo[2])
            print("Status:", processo[3])
            if len(processo) > 4:
                print("Andamento:", processo[4])

def visualizar_detalhes(numero):

    processos = carregar_processos()

    encontrado = False

    for processo in processos:
        if processo[0] == numero:
            print("\n========== DETALHES DO PROCESSO ==========")
            print("Número:", processo[0])
            print("Cliente:", processo[1])
            print("Advogado:", processo[2])
            print("Status:", processo[3])
            if len(processo) > 4:
                print("Andamento:", processo[4])
            encontrado = True
            break
    if encontrado == False:
        print("Processo não encontrado.")

def filtrar_processos(status):

    processos = carregar_processos()

    encontrados = []

    for processo in processos:
        if processo[3].lower() == status.lower():
            encontrados.append(processo)
    if len(encontrados) == 0:
        print("Nenhum processo encontrado nessa situação.")
    else:
        print("\n========== PROCESSOS FILTRADOS ==========")
        for processo in encontrados:
            print("--------------------------------")
            print("Número:", processo[0])
            print("Cliente:", processo[1])
            print("Advogado:", processo[2])
            print("Status:", processo[3])
            if len(processo) > 4:
                print("Andamento:", processo[4])
    return encontrados
