import httpx
from app import config

async def get_session_token():
    """
    Pega um session_token no GLPI.
    Só é chamado quando necessário, nunca na importação.
    """
    url = f"{config.GLPI_API_URL}/initSession"
    headers = {
        "App-Token": config.GLPI_APP_TOKEN,
        "Authorization": f"user_token {config.GLPI_USER_TOKEN}"
    }

    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            resp = await client.get(url, headers=headers)
            resp.raise_for_status()
            data = resp.json()
            return data.get("session_token")
    except Exception as e:
        print(f"❌ Erro ao autenticar no GLPI: {e}")
        raise

async def create_ticket(ticket_data: dict):
    """
    Cria um chamado no GLPI com base nos dados recebidos.
    """
    try:
        session_token = await get_session_token()
    except Exception as e:
        return {"error": f"Falha ao autenticar no GLPI: {e}"}

    url = f"{config.GLPI_API_URL}/Ticket"
    headers = {
        "App-Token": config.GLPI_APP_TOKEN,
        "Session-Token": session_token,
        "Content-Type": "application/json"
    }

    payload = {
        "input": {
            "name": ticket_data.get("titulo", "Chamado via WhatsApp"),
            "content": ticket_data.get("descricao", "Sem descrição"),
            "status": 1,
            "urgency": 3,
            "impact": 2,
            "priority": 3,
            "itilcategories_id": 1  # ajuste conforme seu GLPI
        }
    }

    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            resp = await client.post(url, headers=headers, json=payload)
            resp.raise_for_status()
            return resp.json()
    except Exception as e:
        print(f"❌ Erro ao criar ticket no GLPI: {e}")
        return {"error": f"Falha ao criar ticket no GLPI: {e}"}
