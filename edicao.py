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

            if cliente != "":
                processo[1] = cliente
            if advogado != "":
                processo[2] = advogado
            salvar_processos(processos)
            print("Processo editado com sucesso.")
            encontrado = True
            break
        
    if encontrado == False:
        print("Processo não encontrado.")

def atualizar_andamento():
    processos = carregar_processos()

    numero = input("Informe o número do processo: ").strip()
    encontrado = False
    for processo in processos:
        if processo[0] == numero:
            print("\n======= ATUALIZAÇÃO DO ANDAMENTO DO PROCESSO ========")
            andamento = input("Novo andamento: ").strip()
            
            if andamento != "":
                while len(processo) < 5:
                    processo.append("")
                processo[4] = andamento
                salvar_processos(processos)
                print("Andamento atualizado com sucesso.")
                print("Andamento salvo:", processo[4])
            else:
                print("Nenhum andamento informado. Nenhuma alteração feita.")
            encontrado = True
            break
    if encontrado == False:
        print("Processo não encontrado.")
