def alterar_status():
    status = input("Digite o novo status: ")
    if status == "Em andamento":
        print("Status alterado para Em andamento.")
    elif status == "Concluído":
        print("Status alterado para Concluído.")
    elif status == "Processo cancelado":
        print("Status alterado para Processo cancelado.")