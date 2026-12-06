def cadastrar_processo():
    processos = carregar_processos()

    print("\n--- CADASTRO DE PROCESSO ---")
    numero = input("Informe número do processo: ").strip()
    if numero == "":
        print("É obrigatório o número do processo.")
        return
    for processo in processos:
        if processo["numero"] == numero:
            print("Já existe um processo com este número.")

    advogado = input("Informe o nome do advogado: ").strip()
    cliente = input("Informe o nome do cliente: ").strip()
    situacao = input("Informe a situação do processo: ").strip()
    if situacao == "" or cliente == "" or advogado == "" :
        print("É obrigátorio colocar advogado, cliente e situação.")
        return
    

