import os
from dotenv import load_dotenv

# Carregar .env
load_dotenv()

# WhatsApp
WAHA_API_URL = os.getenv("WAHA_API_URL")       # pega do .env
WAHA_API_TOKEN = os.getenv("WAHA_API_TOKEN")

# GLPI
GLPI_API_URL = os.getenv("GLPI_API_URL")
GLPI_APP_TOKEN = os.getenv("GLPI_APP_TOKEN")
GLPI_USER_TOKEN = os.getenv("GLPI_USER_TOKEN")

# Banco
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./database.db")

# OpenAI
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# ⚙️ Intervalo do reenvio automático
GLPI_RETRY_INTERVAL = int(os.getenv("GLPI_RETRY_INTERVAL", 5))  # default = 5 min