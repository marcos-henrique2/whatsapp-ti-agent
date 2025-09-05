from fastapi import APIRouter
from app.services import glpi

router = APIRouter()

@router.get("/status")
async def check_glpi_status():
    """
    Testa a autenticação no GLPI (gera session_token).
    """
    try:
        token = await glpi.get_session_token()
        return {"status": "ok", "session_token": token}
    except Exception as e:
        return {"status": "erro", "detalhe": str(e)}

@router.post("/create")
async def create_glpi_ticket():
    """
    Cria um ticket de teste no GLPI.
    """
    try:
        ticket = await glpi.create_ticket({
            "titulo": "Chamado de teste via API",
            "descricao": "Esse é um chamado de teste criado pelo FastAPI."
        })
        return {"status": "ok", "ticket": ticket}
    except Exception as e:
        return {"status": "erro", "detalhe": str(e)}
