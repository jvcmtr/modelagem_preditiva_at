import os
from pathlib import Path

from dotenv import load_dotenv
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

MODELS_DIR = Path("./models/")
os.makedirs(MODELS_DIR, exist_ok=True)

DATASET_FILE_PATH = DATA_DIR / "WA_Fn-UseC_-Telco-Customer-Churn.csv"
CONVERSATION_DB_PATH = DATA_DIR / "conversation.db"     # Banco utilizado para sessoes simples (ex9)
CONTEXT_DB_PATH = DATA_DIR / "conversation-context.db"  # Banco utilizado para contextualizar mensagens (ex13)
PIPELINE_PATH = MODELS_DIR / "pipeline.joblib"


# FAST API CONFIG
API_HOST = os.getenv("API_HOST", "localhost")
API_PORT = int(os.getenv("API_PORT", 8000))