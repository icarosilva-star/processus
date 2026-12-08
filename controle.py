from armazenamento import carregar_processos, salvar_processos
STATUS = ["Em Andamento", "Concluído", "Pendente"]

def alterar_status(numero, status):
    processos = carregar_processos()
    numero = numero.strip()
    encontrado = False

    for processo in processos:

        if processo[0] == numero:
            status = status.strip()
            opcoes = { 
                "1": "Em Andamento",
                "2": "Concluído", 
                "3": "Cancelado",
                "4": "arquivado"
            }
            
            status = opcoes.get(status, status)
            for situacao in opcoes.values():
                if status.lower() == situacao.lower():
                    processo[3] = situacao
                    salvar_processos(processos)
                    return "status alterado para: " + situacao
                encontrado = True

                if encontrado == False:
                    raise ValueError("Processo não encontrado.")
                raise ValueError("Status inválido. Nenhuma alteração feita.")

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
                    raise ValueError("processo não encontrado")
                return "processo exluído com sucesso"
                
            