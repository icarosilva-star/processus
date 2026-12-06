from armazenamento import carregar_processos, salvar_processos

def editar_processo():

    processos = carregar_processos()

    numero = input("Informe o número do processo: ").strip()
    encontrado = False

    for processo in processos:
        if processo[0] == numero:
            print("\n======= EDIÇÃO DO PROCESSO ========")
            print("Pressione Enter para manter o valor atual.")
            cliente = input("Cliente (" + processo[1] + "): ").strip()
            advogado = input("Advogado (" + processo[2] + "): ").strip()
