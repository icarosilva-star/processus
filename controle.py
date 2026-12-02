def alterar_status():
    status = input("Digite o novo status: ")
    if status == "Em andamento":
        print("Status do processo alterado para Em andamento.")
    elif status == "Concluído":
        print("Status do processo alterado para Concluído.")
    elif status == "Processo cancelado":
        print("Status do processo alterado para Processo cancelado.") 
    elif status == "Arquivado":
        print("Status do processo alterado para Arquivado.")

