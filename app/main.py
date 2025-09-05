from fastapi import FastAPI
from app.routes import tickets, webhook, glpi_test, chatgpt, whatsapp_test  # <-- adicione whatsapp_test

app = FastAPI(title="WhatsApp TI Agent")

@app.get("/")
def root():
    return {"message": "Agente de TI rodando 🚀"}

# Rotas
app.include_router(tickets.router, prefix="/tickets", tags=["Tickets"])
app.include_router(webhook.router, prefix="/webhook", tags=["Webhook"])
app.include_router(glpi_test.router, prefix="/glpi", tags=["GLPI"])
app.include_router(chatgpt.router, prefix="/chatgpt", tags=["ChatGPT"])
app.include_router(whatsapp_test.router, prefix="/whatsapp", tags=["WhatsApp"])  # <-- adicione aqui
