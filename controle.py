from armazenamento import carregar_processos, salvar_processos

STATUS = ["Em andamento", "Concluído", "Processo cancelado", "Arquivado"]


def alterar_status(numero, status):
    processos = carregar_processos()
    numero = numero.strip()
    encontrado = False

    for processo in processos:
        if processo[0] == numero:
            status = status.strip()
            opcoes = {
                "1": "Em andamento",
                "2": "Concluído",
                "3": "Processo cancelado",
                "4": "Arquivado"
            }

            status = opcoes.get(status, status)
            for situacao in opcoes.values():
                if status.lower() == situacao.lower():
                    processo[3] = situacao
                    salvar_processos(processos)
                    return "Status do processo alterado para " + situacao
            encontrado = True
            break

    if encontrado == False:
        raise ValueError("Processo não encontrado.")
    raise ValueError("Status inválido.")

def excluir_processo(numero):
    processos = carregar_processos()

    numero = numero.strip()
    encontrado = False
    for processo in processos:
        if processo[0] == numero:
            processos.remove(processo)
            salvar_processos(processos)
            encontrado = True
            break

    if encontrado == False:
        raise ValueError("Processo não encontrado.")
    return "Processo excluído com sucesso."
