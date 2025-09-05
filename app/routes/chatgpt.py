from fastapi import APIRouter
from app.services import chatgpt

router = APIRouter()

@router.post("/ask")
async def ask_chatgpt(mensagem: str):
    """
    Envia uma mensagem para o ChatGPT e recebe a resposta.
    """
    resposta = await chatgpt.enviar_mensagem_chatgpt(mensagem)
    return {"resposta": resposta}
