from armazenamento import carregar_processos, salvar_processos
from listagem import visualizar_detalhes
def cadastrar_processo():
    processos = carregar_processos()

    print("\n--- CADASTRO DE PROCESSO ---")
    numero = input("Informe número do processo: ").strip()
    if numero == "":
        print("É obrigatório o número do processo.")
        return
    for processo in processos:
        if processo[0] == numero:
            print("Já existe um processo com este número.")
            return

    advogado = input("Informe o nome do advogado: ").strip()
    cliente = input("Informe o nome do cliente: ").strip()
    situacao = input("Informe a situação do processo: ").strip()
    if situacao == "" or cliente == "" or advogado == "":
        print("É obrigatório informar advogado, cliente e situação.")
        return
    
    processos.append([numero, cliente, advogado, situacao,""])
    salvar_processos(processos)
    print("Processo cadastrado.")

def consultar_processo():
    numero = input("Informe o número do processo: ").strip()
    visualizar_detalhes(numero)

