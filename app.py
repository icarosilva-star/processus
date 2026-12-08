import secrets

from flask import Flask, flash, redirect, render_template, request, url_for

from cadastro_consulta import cadastrar_processo, consultar_processo
from controle import STATUS, alterar_status, excluir_processo
from edicao import editar_processo, atualizar_andamento
from listagem import filtrar_processos, listar_processos


app = Flask(__name__)
app.secret_key = secrets.token_hex(32)
app.config["TEMPLATES_AUTO_RELOAD"] = True


def exibir_pagina(processos, resultados=None, busca="", filtro_status="", **campos):
    return render_template(
        "index.html", processos=processos if resultados is None else resultados,
        total=len(processos),
        em_andamento=sum(p[3] == "Em andamento" for p in processos),
        concluidos=sum(p[3] == "Concluído" for p in processos),
        arquivados=sum(p[3] == "Arquivado" for p in processos),
        busca=busca, filtro_status=filtro_status, opcoes_status=STATUS,
        **campos,
    )


@app.get("/")
def index():
    processos = listar_processos()
    busca = request.args.get("busca", "").strip()
    status = request.args.get("status", "").strip()
    numero_edicao = request.args.get("editar", "").strip()
    resultados = filtrar_processos(status) if status else processos
    filtrados = [
        p for p in resultados
        if busca.lower() in " ".join(p[:3] + p[5:7]).lower()
    ]
    return exibir_pagina(
        processos, resultados=filtrados, busca=busca, filtro_status=status,
        edicao=consultar_processo(numero_edicao) if numero_edicao else None,
    )


@app.post("/salvar")
def salvar():
    processos = listar_processos()
    original = request.form.get("original", "").strip()
    dados = [request.form.get(campo, "").strip() for campo in (
        "numero", "cliente", "advogado", "status", "andamento",
        "cliente_adicional", "advogado_adicional",
    )]
    numero, cliente, advogado, status, andamento, cliente_adicional, advogado_adicional = dados

    def erro(mensagem):
        flash(mensagem, "erro")
        return exibir_pagina(
            processos,
            edicao=dados if original else None, formulario=dados,
            original=original,
        ), 400

    if not all([numero, cliente, advogado, status]):
        return erro("Preencha número, cliente, advogado e situação.")
    existente = consultar_processo(original) if original else None
    if original and existente is None:
        return erro("Processo não encontrado.")
    if status not in STATUS and (existente is None or status != existente[3]):
        return erro("Selecione uma situação válida.")

    try:
        if original:
            if numero != original:
                raise ValueError("O número identifica o processo e não pode ser alterado na edição.")
            editar_processo(original, cliente, advogado, cliente_adicional, advogado_adicional)
            if status != existente[3]:
                alterar_status(original, status)
        else:
            cadastrar_processo(numero, cliente, advogado, status, cliente_adicional, advogado_adicional)
        if andamento:
            atualizar_andamento(numero, andamento)
    except ValueError as exc:
        return erro(str(exc))
    return redirect(url_for("index"))


@app.post("/excluir")
def excluir():
    numero = request.form.get("numero", "").strip()
    try:
        excluir_processo(numero)
    except ValueError as exc:
        flash(str(exc), "erro")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, use_reloader=True)
