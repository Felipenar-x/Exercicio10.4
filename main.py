from fastapi import FastAPI

app = FastAPI()

tarefas = [
    {"id": 1, "titulo": "Estudar FastAPI", "concluida": False},
    {"id": 2, "titulo": "Testar com Postman", "concluida": True}
]

@app.get("/")
def home():
    return {"mensagem": "API RESTful FastAPI funcionando"}

@app.get("/tarefas")
def listar_tarefas():
    return tarefas

@app.get("/tarefas/{tarefa_id}")
def buscar_tarefa(tarefa_id: int):
    for tarefa in tarefas:
        if tarefa["id"] == tarefa_id:
            return tarefa
    return {"erro": "Tarefa não encontrada"}

@app.post("/tarefas")
def criar_tarefa(tarefa: dict):
    nova_tarefa = {
        "id": len(tarefas) + 1,
        "titulo": tarefa["titulo"],
        "concluida": tarefa.get("concluida", False)
    }
    tarefas.append(nova_tarefa)
    return nova_tarefa

@app.put("/tarefas/{tarefa_id}")
def atualizar_tarefa(tarefa_id: int, tarefa_atualizada: dict):
    for tarefa in tarefas:
        if tarefa["id"] == tarefa_id:
            tarefa["titulo"] = tarefa_atualizada.get("titulo", tarefa["titulo"])
            tarefa["concluida"] = tarefa_atualizada.get("concluida", tarefa["concluida"])
            return tarefa
    return {"erro": "Tarefa não encontrada"}

@app.delete("/tarefas/{tarefa_id}")
def deletar_tarefa(tarefa_id: int):
    for tarefa in tarefas:
        if tarefa["id"] == tarefa_id:
            tarefas.remove(tarefa)
            return {"mensagem": "Tarefa removida com sucesso"}
    return {"erro": "Tarefa não encontrada"}
