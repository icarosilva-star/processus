from armazenamento import carregar_processos, salvar_processos

def editar_processo():

    processos = carregar_processos()

    numero = input("Informe o número do processo: ").strip()
    encontrado = False