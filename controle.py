from armazenamento import carregar_processos, salvar_processos

def alterar_status():
    processos = carregar_processos()
    numero=input("Digite o ID do processo: ").strip()
    encontrado = False

    for processo in processos:
        if processo [0]== numero:
            print("1. Em andamento")
            print("2. Concluído")
            print("3. Processo cancelado")  
            print("4. Arquivado")

            status = input("Digite o novo status do processo: ").strip()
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
                    print("status do processo alterado para" + situacao)
                    return
            print("status invalido")
            encontrado = True
            break

    if encontrado == False:
        print("Processo não encontrado.")   