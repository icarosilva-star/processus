import csv
from pathlib import Path


ARQUIVO_PROCESSOS = Path(__file__).resolve().parent / "processos.csv"


def carregar_processos():
    try:
        with ARQUIVO_PROCESSOS.open("r", encoding="utf-8", newline="") as arquivo:
            return [linha for linha in csv.reader(arquivo) if linha]
    except FileNotFoundError:
        return []


def salvar_processos(processos):
    with ARQUIVO_PROCESSOS.open("w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerows(processos)
