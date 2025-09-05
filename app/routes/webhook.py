from fastapi import APIRouter, Request
from app.services import bot
from app.database import SessionLocal
from sqlalchemy.orm import Session

router = APIRouter()

@router.post("/webhook")
async def webhook(request: Request):
    """
    Recebe as mensagens do WhatsApp e passa para o processamento.
    """
    body = await request.json()
    remetente = body['messages'][0]['from']
    texto = body['messages'][0]['text']['body']
    
    db: Session = SessionLocal()  # Cria uma sessão com o banco de dados

    # Processa a mensagem e cria um ticket, se necessário
    ticket = await bot.processar_mensagem(db, remetente, texto)

    db.close()  # Fecha a sessão do banco de dados

    return {"status": "ok"}
