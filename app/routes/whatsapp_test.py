from fastapi import APIRouter
from app.services import whatsapp

router = APIRouter()

@router.get("/status")
async def check_status():
    return await whatsapp.get_status()

@router.post("/send")
async def send_message(phone: str, text: str, session: str = "default"):
    return await whatsapp.send_message(phone, text, session)
