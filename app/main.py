from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from .database import engine, Base, SessionLocal
from . import models, schemas, crud

# Cria as tabelas no banco de dados SQLite caso elas não existam.
# Na mentalidade GSD, isso simplifica o início sem precisarmos de migrações complexas agora.
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Gerenciador de Tarefas API",
    description="API REST para gerenciamento de tarefas - Sprint 1 (MVP)",
    version="1.0.0"
)

# Dependência para abrir e fechar a sessão do banco de dados a cada requisição.
# Isso garante que não haverá vazamento de conexões.
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# --- ROTAS DA API (ENDPOINTS) ---

# 1. Criar uma nova tarefa (RF-01)
@app.post("/tarefas/", response_model=schemas.TarefaResponse, status_code=status.HTTP_201_CREATED)
def criar_nova_tarefa(tarefa: schemas.TarefaCreate, db: Session = Depends(get_db)):
    return crud.criar_tarefa(db=db, tarefa=tarefa)


# 2. Listar todas as tarefas (RF-02 / RF-03 parcial)
@app.get("/tarefas/", response_model=List[schemas.TarefaResponse])
def listar_tarefas(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_tarefas(db=db, skip=skip, limit=limit)


# 3. Atualizar uma tarefa por ID (RF-01)
@app.put("/tarefas/{tarefa_id}", response_model=schemas.TarefaResponse)
def atualizar_tarefa_existente(tarefa_id: int, tarefa_atualizada: schemas.TarefaCreate, db: Session = Depends(get_db)):
    tarefa = crud.atualizar_tarefa(db=db, tarefa_id=tarefa_id, tarefa_atualizada=tarefa_atualizada)
    if tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return tarefa


# 4. Marcar uma tarefa como concluída (RF-02)
@app.patch("/tarefas/{tarefa_id}/concluir", response_model=schemas.TarefaResponse)
def marcar_tarefa_como_concluida(tarefa_id: int, db: Session = Depends(get_db)):
    tarefa = crud.concluir_tarefa(db=db, tarefa_id=tarefa_id)
    if tarefa is None:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return tarefa


# 5. Excluir uma tarefa (RF-01)
@app.delete("/tarefas/{tarefa_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_tarefa(tarefa_id: int, db: Session = Depends(get_db)):
    sucesso = crud.excluir_tarefa(db=db, tarefa_id=tarefa_id)
    if not sucesso:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return None