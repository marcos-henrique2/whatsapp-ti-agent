from app.services import whatsapp

# Coloque aqui o número do seu WhatsApp, no formato completo sem "+" ou espaços
MEU_NUMERO = "5562982262543"  # Substitua pelo seu número real

def testar_waha():
    print("Verificando status do WAHA...")

    # Como get_status() não é async, chamamos direto
    try:
        status = whatsapp.get_status()  # função síncrona
        print("Status do WAHA:", status)
    except AttributeError:
        print("O módulo whatsapp não possui get_status()")

    print(f"Tentando enviar mensagem de teste para {MEU_NUMERO}...")
    try:
        resposta = whatsapp.send_message(MEU_NUMERO, "Teste de envio WAHA 🚀")
        print("Resposta ao enviar mensagem:", resposta)
    except Exception as e:
        print("Erro ao enviar mensagem:", e)

if __name__ == "__main__":
    testar_waha()
