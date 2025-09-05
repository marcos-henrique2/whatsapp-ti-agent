import requests
from app import config

def send_message(phone: str, text: str, session: str = "default"):
    """
    Envia uma mensagem para o WhatsApp via API com timeout.
    """
    url = f"{config.WAHA_API_URL}/api/messages/send"
    payload = {
        "session": session,
        "chatId": f"{phone}@c.us",
        "text": text
    }
    headers = {
        "Authorization": f"Bearer {config.WAHA_API_TOKEN}"
    }

    try:
        response = requests.post(url, json=payload, headers=headers, timeout=10)
        if response.status_code == 200:
            print(f"Mensagem enviada para {phone}: {text}")
            return response.json()  # Retorna a resposta da API
        else:
            print(f"Erro ao enviar mensagem para {phone}: {response.status_code}")
            return {"error": response.status_code}
    except requests.exceptions.Timeout:
        print(f"Erro: Timeout ao enviar mensagem para {phone}")
        return {"error": "timeout"}
    except requests.exceptions.RequestException as e:
        print(f"Erro ao enviar mensagem para {phone}: {e}")
        return {"error": str(e)}

# ⚡ Função nova
def get_status():
    """
    Retorna status do serviço WhatsApp (ssmulado).
    """
    return {"status": "online", "message": "Serviço WhatsApp ativo"}
