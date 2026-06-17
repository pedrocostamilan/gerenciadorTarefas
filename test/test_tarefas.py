import pytest
from pydantic import ValidationError
from fastapi.testclient import TestClient

from app.main import app
from app import schemas

client = TestClient(app)

# 1. TESTE UNITÁRIO

def test_tarefa_sem_titulo():

    # Foco: Testa apenas a regra de negócio isolada, sem usar API ou Banco de Dados.
    # Verifica se o Pydantic bloqueia a criação de uma tarefa caso o título esteja faltando.
    # Usamos o pytest.raises para dizer: "Eu espero que a linha abaixo gere um erro"

    with pytest.raises(ValidationError):
        # Tentamos criar a tarefa apenas com descrição, sem o título obrigatório
        schemas.TarefaCreate(descricao="Teste de falha", prioridade="baixa")


# 2. TESTE DE INTEGRAÇÃO 

def test_integracao():

    # Foco: Comunicação entre a Rota (FastAPI) e o Banco de Dados.

    nova_tarefa = {
        "titulo": "Aprender Pytest no Python",
        "descricao": "Escrever testes",
        "prioridade": "alta"
    }
    
    response = client.post("/tarefas/", json=nova_tarefa)
    
    assert response.status_code == 201
    assert response.json()["titulo"] == "Aprender Pytest no Python"
    assert "id" in response.json()


# 3. TESTE DE SISTEMA (E2E - End-to-End)

def test_e2e():

    # Foco: Jornada completa do usuário no sistema.
    # Cria -> Lista para verificar -> Deleta -> Lista para garantir que sumiu.
    # PASSO 1: Criar a tarefa
    
    tarefa_dados = {"titulo": "Tarefa E2E", "descricao": "Fluxo completo de ponta a ponta"}
    response_post = client.post("/tarefas/", json=tarefa_dados)
    
    assert response_post.status_code == 201
    tarefa_id = response_post.json()["id"]

    # PASSO 2: Listar as tarefas e garantir que a nova está lá
    response_get = client.get("/tarefas/")
    assert response_get.status_code == 200
    
    # Extrai apenas os IDs das tarefas retornadas para checar se o nosso ID está lá
    tarefas_retornadas = response_get.json()
    ids_retornados = [tarefa["id"] for tarefa in tarefas_retornadas]
    assert tarefa_id in ids_retornados

    # PASSO 3: Deletar a tarefa recém-criada
    response_delete = client.delete(f"/tarefas/{tarefa_id}")
    assert response_delete.status_code == 204 # 204 significa 'Sem Conteúdo' (sucesso ao deletar)

    # PASSO 4: Listar novamente e confirmar que o ID sumiu do banco
    response_get_final = client.get("/tarefas/")
    tarefas_finais = response_get_final.json()
    ids_finais = [tarefa["id"] for tarefa in tarefas_finais]
    
    assert tarefa_id not in ids_finais