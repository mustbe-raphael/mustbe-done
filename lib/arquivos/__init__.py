import json

ARQUIVO_JSON = "tasks.json"

def salvar_tarefas(task_list):
    with open(ARQUIVO_JSON, "w", encoding="utf-8") as arquivo:
        json.dump(task_list, arquivo, ensure_ascii=False, indent=4)

def carregar_tarefas():
    try:
        with open(ARQUIVO_JSON, "r", encoding="utf-8") as arquivo:
            lista_json = json.load(arquivo)
    except FileNotFoundError:
        lista_json = list()
    return lista_json


