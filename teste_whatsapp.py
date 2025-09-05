from app.services import whatsapp

# Substitua pelo número do seu próprio WhatsApp ou de alguém que você sabe que está cadastrado
numero_teste = "5562982262543"

# Testa o status
status = whatsapp.get_status()
print("Status do WhatsApp:", status)

# Testa enviar mensagem
resposta = whatsapp.send_message(numero_teste, "Teste de envio")
print("Resposta ao enviar mensagem:", resposta)
