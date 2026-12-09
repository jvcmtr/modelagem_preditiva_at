import os
from dotenv import load_dotenv
from pathlib import Path



load_dotenv()

# POLITICAS
PATH_POLITICA_CANCELAMENTO = Path("./policies/politica_cancelamento.txt")
POLITICA_CANCELAMENTO = PATH_POLITICA_CANCELAMENTO.read_text(encoding="utf-8")

#  INTEGRAÇÃO COM GEMINI
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", None)
if not GEMINI_API_KEY:
    print("[ERRO] A variavel `GEMINI_API_KEY` não está configurada no arquivo `.env`")
GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"
GEMINI_TARGET_MODEL = "gemini-3.5-flash-lite"

# DADOS E PERSISTENCIA
DATA_DIR = Path("./data/")
os.makedirs(DATA_DIR, exist_ok=True)
CONVERSATION_DB_PATH = DATA_DIR / f"conversation.db"