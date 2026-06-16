from sqlalchemy.orm import Session
from . import models, schemas

# 1. Buscar uma tarefa única por ID
def get_tarefa(db: Session, tarefa_id: int):
    return db.query(models.Tarefa).filter(models.Tarefa.id == tarefa_id).first()

# 2. Listar todas as tarefas (com suporte a paginação simples)
def get_tarefas(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Tarefa).offset(skip).limit(limit).all()

# 3. Criar uma nova tarefa
def criar_tarefa(db: Session, tarefa: schemas.TarefaCreate):
    # Transforma os dados que vieram da internet (schema) em um modelo do banco de dados
    db_tarefa = models.Tarefa(
        titulo=tarefa.titulo,
        descricao=tarefa.descricao,
        data_vencimento=tarefa.data_vencimento,
        prioridade=tarefa.prioridade
    )
    db.add(db_tarefa)  # Adiciona na fila de inserção
    db.commit()        # Salva de fato no banco de dados
    db.refresh(db_tarefa)  # Atualiza o objeto com o ID gerado pelo banco
    return db_tarefa

# 4. Atualizar uma tarefa existente (RF-01)
def atualizar_tarefa(db: Session, tarefa_id: int, tarefa_atualizada: schemas.TarefaCreate):
    db_tarefa = get_tarefa(db, tarefa_id)
    if db_tarefa:
        db_tarefa.titulo = tarefa_atualizada.titulo
        db_tarefa.descricao = tarefa_atualizada.descricao
        db_tarefa.data_vencimento = tarefa_atualizada.data_vencimento
        db_tarefa.prioridade = tarefa_atualizada.prioridade
        db.commit()
        db.refresh(db_tarefa)
    return db_tarefa

# 5. Marcar como concluída (RF-02)
def concluir_tarefa(db: Session, tarefa_id: int):
    db_tarefa = get_tarefa(db, tarefa_id)
    if db_tarefa:
        db_tarefa.concluida = True
        db.commit()
        db.refresh(db_tarefa)
    return db_tarefa

# 6. Excluir uma tarefa (RF-01)
def excluir_tarefa(db: Session, tarefa_id: int):
    db_tarefa = get_tarefa(db, tarefa_id)
    if db_tarefa:
        db.delete(db_tarefa)  # Remove do banco
        db.commit()           # Confirma a remoção
        return True
    return False