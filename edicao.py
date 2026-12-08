from armazenamento import carregar_processos, salvar_processos

def editar_processo(numero, cliente, advogado, cliente_adicional, advogado_adicional):
    processos = carregar_processos()
    numero = numero.strip()
    encontrado = False

    for processo in processos:
        if processo[0] == numero:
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
            break

    if encontrado == False:
        raise ValueError("Processo não encontrado.")
    return "processo editado com sucesso."
    
def atualizar_andamento(numero, andamento):
    processos = carregar_processos()

    numero = numero.strip()
    encontrado = False
    for processo in processos:
        if processo[0] == numero:
            andamento = andamento.strip()
            if andamento != "":
                while len(processo) < 5:
                    processo.append("")
                processo[4] = andamento
                salvar_processos(processos)
                mensagem = "Andamento atualizado com sucesso."
            else:
                mensagem = "Nenhum andamento informado. Nenhuma alteração feita."
            encontrado = True
            break

    if encontrado == False:
        raise ValueError("Processo não encontrado.")
    return mensagem
    
           
