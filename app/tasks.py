from apscheduler.schedulers.asyncio import AsyncIOScheduler
from app.database import SessionLocal
from app import models, config
from app.services import glpi, whatsapp
from datetime import datetime

scheduler: AsyncIOScheduler | None = None  # referência global
last_run_time: datetime | None = None      # última execução real

async def retry_all_glpi():
    global last_run_time
    last_run_time = datetime.utcnow()  # salva a hora da execução

    db = SessionLocal()
    try:
        pendentes = db.query(models.Ticket).filter(
            (models.Ticket.glpi_id == None) |
            (models.Ticket.glpi_status.like("falha%"))
        ).all()

        if not pendentes:
            print(f"⏳ [{last_run_time}] Nenhum ticket pendente para reenviar ao GLPI.")
            return

        print(f"🔄 [{last_run_time}] Tentando reenviar {len(pendentes)} tickets pendentes ao GLPI...")

        for ticket in pendentes:
            glpi_ticket = await glpi.create_ticket({
                "titulo": f"Chamado de {ticket.nome or 'Usuário'} - Loja {ticket.loja or 'N/A'}",
                "descricao": f"Ramal: {ticket.ramal or 'N/A'}\n\n{ticket.descricao or ''}"
            })

            if "id" in glpi_ticket:
                ticket.glpi_id = glpi_ticket["id"]
                ticket.glpi_status = "sucesso"
                await whatsapp.send_message(
                    ticket.remetente.replace("@c.us", ""),
                    f"✅ Seu chamado foi reenviado e registrado no GLPI!\nNúmero do ticket: *{ticket.glpi_id}*"
                )
                print(f"✅ Ticket {ticket.id} reenviado com sucesso → GLPI ID {ticket.glpi_id}")
            else:
                ticket.glpi_status = f"falha: {glpi_ticket.get('error', 'desconhecido')}"
                print(f"❌ Falha ao reenviar ticket {ticket.id}: {ticket.glpi_status}")

        db.commit()
    finally:
        db.close()

def start_scheduler():
    global scheduler
    scheduler = AsyncIOScheduler()
    scheduler.add_job(retry_all_glpi, "interval", minutes=config.GLPI_RETRY_INTERVAL, id="retry_glpi")
    scheduler.start()
    print(f"⏰ Scheduler iniciado: retry_all_glpi rodando a cada {config.GLPI_RETRY_INTERVAL} minutos.")
