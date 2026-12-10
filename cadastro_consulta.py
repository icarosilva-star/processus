from armazenamento import carregar_processos, salvar_processos
from listagem import visualizar_detalhes

def cadastrar_processo(numero, cliente, advogado, situacao, cliente_adicional="", advogado_adicional=""):
    processos = carregar_processos()

    numero = numero.strip()
    if numero == "":
        raise ValueError("É obrigatório o número do processo.")     
    for processo in processos:
        if processo[0] == numero:
            raise ValueError("Já existe um processo com este número.")
        
    advogado = advogado.strip()
    cliente = cliente.strip()
    situacao = situacao.strip()
    if situacao == "" or cliente == "" or advogado == "":
        raise ValueError("É obrigatório informar advogado, cliente e situação.")        
    cliente_adicional = cliente_adicional.strip()
    advogado_adicional = advogado_adicional.strip()
    processos.append([numero, cliente, advogado, situacao, "", cliente_adicional, advogado_adicional])
    salvar_processos(processos)
    return "Processo cadastrado."

def consultar_processo(numero):
    numero = numero.strip()
    return visualizar_detalhes(numero)

