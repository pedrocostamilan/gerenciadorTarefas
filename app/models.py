from sqlalchemy import Column, Integer, String, Boolean
from .database import Base

class Tarefa(Base):
    # Define o nome da tabela que será criada no banco de dados SQLite
    __tablename__ = "tarefas"

    # Colunas da tabela
    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String, index=True)
    descricao = Column(String, nullable=True)  # nullable=True significa que não é obrigatório
    
    # Para o MVP (GSD), vamos salvar a data como um simples texto (String). 
    # Depois, em uma fase de refatoração, podemos mudar para um formato Date real.
    data_vencimento = Column(String, nullable=True) 
    
    prioridade = Column(String, default="baixa")
    concluida = Column(Boolean, default=False)