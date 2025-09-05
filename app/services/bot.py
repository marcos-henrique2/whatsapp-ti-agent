from sqlalchemy.orm import Session
from app.services import chatgpt, whatsapp
from app import models, database
import asyncio

async def processar_mensagem(db: Session, remetente: str, texto: str):
    """
    Processa a mensagem do usuário, coleta as informações necessárias e cria um ticket.
    """
    # Tenta encontrar um ticket em andamento
    ticket = db.query(models.Ticket).filter(
        models.Ticket.remetente == remetente,
        models.Ticket.status == "em_andamento"
    ).first()

    if not ticket:
        # Se não encontrar um ticket, cria um novo
        ticket = models.Ticket(remetente=remetente, etapa="nome", ultima_mensagem=texto)
        db.add(ticket)
        db.commit()
        db.refresh(ticket)
        await whatsapp.send_message(remetente.replace("@c.us", ""), "👤 Qual é o seu *nome*?")
        return ticket

    # Continua com as etapas do ticket
    if ticket.etapa == "nome":
        ticket.nome = texto
        ticket.etapa = "loja"
        await whatsapp.send_message(remetente.replace("@c.us", ""), "🏢 Qual loja você pertence?")
    elif ticket.etapa == "loja":
        ticket.loja = texto
        ticket.etapa = "ramal"
        await whatsapp.send_message(remetente.replace("@c.us", ""), "📞 Qual é o seu *ramal*?")
    elif ticket.etapa == "ramal":
        ticket.ramal = texto
        ticket.etapa = "descricao"
        await whatsapp.send_message(remetente.replace("@c.us", ""), "📝 Descreva o problema que você está enfrentando.")
    elif ticket.etapa == "descricao":
        ticket.descricao = texto
        ticket.status = "completo"
        ticket.etapa = "finalizado"
        
        # Chama o ChatGPT para ajudar a fornecer uma resposta para o problema
        try:
            resposta_chatgpt = await asyncio.wait_for(
                chatgpt.enviar_mensagem_chatgpt(f"Como posso resolver o seguinte problema: {ticket.descricao}"),
                timeout=10  # Timeout de 10 segundos
            )
        except asyncio.TimeoutError:
            resposta_chatgpt = "Desculpe, não consegui obter uma resposta a tempo. Tente novamente mais tarde."

        # Envia a resposta do ChatGPT para o usuário no WhatsApp
        await whatsapp.send_message(remetente.replace("@c.us", ""), f"📝 Resposta do ChatGPT: {resposta_chatgpt}")
        
        # Finaliza o ticket no banco de dados
        db.commit()
        db.refresh(ticket)

        # Envia a confirmação para o usuário
        await whatsapp.send_message(remetente.replace("@c.us", ""), f"✅ Seu chamado foi registrado com sucesso!\nNúmero do ticket: *{ticket.id}*")
    
    return ticket
