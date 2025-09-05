from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import models, schemas, database
from app.services import glpi, whatsapp

router = APIRouter()

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 📌 Lista todos os tickets
@router.get("/", response_model=list[schemas.TicketResponse])
def listar_tickets(db: Session = Depends(get_db)):
    return db.query(models.Ticket).all()

# 📌 Busca ticket por ID
@router.get("/{ticket_id}", response_model=schemas.TicketResponse)
def obter_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = db.query(models.Ticket).filter(models.Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket não encontrado")
    return ticket

# 📌 Lista tickets não enviados ao GLPI
@router.get("/pending-glpi", response_model=list[schemas.TicketResponse])
def listar_tickets_pendentes_glpi(db: Session = Depends(get_db)):
    return db.query(models.Ticket).filter(
        (models.Ticket.glpi_id == None) |
        (models.Ticket.glpi_status.like("falha%"))
    ).all()

# 📌 Reenvia um ticket específico
@router.post("/{ticket_id}/retry-glpi", response_model=schemas.TicketResponse)
async def reenviar_ticket_glpi(ticket_id: int, db: Session = Depends(get_db)):
    ticket = db.query(models.Ticket).filter(models.Ticket.id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket não encontrado")

    if ticket.glpi_id:
        raise HTTPException(status_code=400, detail=f"Ticket já possui GLPI ID {ticket.glpi_id}")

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
    else:
        ticket.glpi_status = f"falha: {glpi_ticket.get('error', 'desconhecido')}"

    db.commit()
    db.refresh(ticket)
    return ticket

# 📌 Reenvia todos os tickets pendentes
@router.post("/retry-all-glpi")
async def reenviar_todos_tickets_glpi(db: Session = Depends(get_db)):
    pendentes = db.query(models.Ticket).filter(
        (models.Ticket.glpi_id == None) |
        (models.Ticket.glpi_status.like("falha%"))
    ).all()

    resultados = []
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
            resultados.append({"ticket_id": ticket.id, "status": "sucesso", "glpi_id": ticket.glpi_id})
        else:
            ticket.glpi_status = f"falha: {glpi_ticket.get('error', 'desconhecido')}"
            resultados.append({"ticket_id": ticket.id, "status": "falha", "detalhe": ticket.glpi_status})

    db.commit()
    return {"reenviados": resultados, "total": len(resultados)}
