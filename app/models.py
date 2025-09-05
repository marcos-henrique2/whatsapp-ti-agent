from sqlalchemy import Column, Integer, String, Text
from app.database import Base

class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)
    remetente = Column(String, index=True)
    nome = Column(String, nullable=True)
    loja = Column(String, nullable=True)
    ramal = Column(String, nullable=True)
    descricao = Column(Text, nullable=True)
    status = Column(String, default="em_andamento")
    etapa = Column(String, default="nome")  # Indica em qual etapa o ticket está
    ultima_mensagem = Column(Text, nullable=True)
