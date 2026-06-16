from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Define o endereço do banco de dados. 
# O SQLite criará um arquivo chamado 'tarefas.db' na raiz do seu projeto.
SQLALCHEMY_DATABASE_URL = "sqlite:///./tarefas.db"

# O 'engine' é o motor responsável por traduzir o Python para comandos do banco.
# "check_same_thread": False é uma exigência específica do SQLite ao ser usado com FastAPI.
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# SessionLocal é a nossa fábrica de conexões. Cada vez que uma requisição chegar na API, 
# usaremos isso para abrir uma "conversa" com o banco e depois fechar.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base é a classe mãe que o SQLAlchemy usará para entender quais das nossas 
# classes Python (que faremos no models.py) devem virar tabelas reais no banco.
Base = declarative_base()