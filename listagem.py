from armazenamento import carregar_processos

def listar_processos():
    processos = carregar_processos()
    return processos

def visualizar_detalhes(numero):
    processos = carregar_processos()
    encontrado = False
    detalhes = None
    for processo in processos:
        if processo[0] == numero:
            detalhes = processo
            encontrado = True
            break
    if encontrado == False:
        return None
    return detalhes

def filtrar_processos(status):
    processos = carregar_processos()
    encontrados = []
    for processo in processos:
        if processo[3].lower() == status.lower():
            encontrados.append(processo)
    return encontrados

