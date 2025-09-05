from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

# Carregando a URL do banco de dados do arquivo .env
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./test.db")  # Ajuste conforme necessário

# Criando o motor de banco de dados
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})  # Para SQLite, se não usar MySQL/PostgreSQL

# Criando a base para os modelos
Base = declarative_base()

# Criando a sessão local
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
