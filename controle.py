from armazenamento import carregar_processos, salvar_processos

def editar_processo(numero, cliente, advogado, cliente_adicional="", advogado_adicional=""):
    processos = carregar_processos()
    numero=numero.strip()
    encontrado = False

    for processo in processos:
        if processo [0]== numero:
            cliente = cliente.strip()
            advogado = advogado.strip()
            if cliente != "":
                processo[1] = cliente
            if advogado != "":
                processo[2] = advogado
            while len(processo) < 7:
                processo.append("")
            processo[5] = cliente_adicional.strip()
            processo[6] = advogado_adicional.strip()
            salvar_processos(processos)
            encontrado = True

    if encontrado == False:
        raise ValueError("Processo não encontrado.")
    return "Processo editado com sucesso."

def atualizar_andamento(numero, andamento):
    processos = carregar_processos()
    numero = numero.strip()
    encontrado = False



def excluir_processo(numero, andamento):
    processos = carregar_processos()

    numero = input("Informe o número do processo que será excluído: ").strip()
    encontrado = False

    for processo in processos:
        if processo[0] == numero:
            andadamento= andamento.strip()

            if confirmacao.lower() == 's':
                processos.remove(processo)
                salvar_processos(processos)
                print("Processo excluído com sucesso.")
            else:
                print("Exclusão do processo cancelada.")

            encontrado = True
            break

    if encontrado == False:
        print("Processo não encontrado.")    

    
