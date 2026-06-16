from pydantic import BaseModel
from typing import Optional

# 1. Base: Contém os campos comuns. O usuário preenche isso ao criar ou editar.
class TarefaBase(BaseModel):
    titulo: str
    descricao: Optional[str] = None
    data_vencimento: Optional[str] = None
    prioridade: str = "baixa"

# 2. Create: Usado especificamente para a rota de criação. 
# Herda tudo de TarefaBase (não precisamos digitar os campos de novo).
class TarefaCreate(TarefaBase):
    pass

# 3. Response: É o formato que a API vai devolver para o usuário.
# Além dos dados básicos, inclui os dados gerados pelo banco (id e status).
class TarefaResponse(TarefaBase):
    id: int
    concluida: bool

    # Essa configuração é obrigatória para o Pydantic entender os objetos do SQLAlchemy
    class Config:
        from_attributes = True