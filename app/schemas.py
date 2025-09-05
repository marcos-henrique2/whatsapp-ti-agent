from pydantic import BaseModel
from typing import Optional

class TicketBase(BaseModel):
    nome: Optional[str] = None
    loja: Optional[str] = None
    descricao: Optional[str] = None
    ramal: Optional[str] = None
    titulo: Optional[str] = None
    ip: Optional[str] = None
    foto_url: Optional[str] = None
    status: Optional[str] = "em_andamento"
    etapa: Optional[str] = None
    remetente: str
    ultima_mensagem: Optional[str] = None
    glpi_id: Optional[int] = None
    glpi_status: Optional[str] = None

class TicketCreate(TicketBase):
    pass

class TicketResponse(TicketBase):
    id: int

    class Config:
        from_attributes = True
