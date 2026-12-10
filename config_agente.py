import asyncio
from openai import AsyncOpenAI
from agents import Agent, Runner, OpenAIChatCompletionsModel, SQLiteSession
from constants import GEMINI_API_KEY, GEMINI_API_URL, GEMINI_TARGET_MODEL, POLITICA_CANCELAMENTO, CONVERSATION_DB_PATH


MODEL_INSTRUCTION=f"""
Você é um agente que assiste o time de retenção da TeleConnect e tem o objetivo 
de esclarecer a respeito da politica de cancelamento. Seja cordial, direto e objetivo.
---- POLITICA DE CANCELAMENTO ----
{POLITICA_CANCELAMENTO} 
"""

gemini_client = AsyncOpenAI(api_key=GEMINI_API_KEY, base_url=GEMINI_API_URL)
model = OpenAIChatCompletionsModel( model=GEMINI_TARGET_MODEL, openai_client=gemini_client)
agent = Agent(name="TeleConnectChurnAgent_ex9", instructions=MODEL_INSTRUCTION, model=model)

sessions = {}

def open_session(key):
    if key not in sessions:
        sessions[key] = SQLiteSession(key, db_path=CONVERSATION_DB_PATH)
    return sessions[key]

async def ask(question, session_key=None, verbose=True, agent=agent):
    session = None
    if session_key and session_key not in sessions:
        print("[ERRO] A `session_key` fornescida não é valida.")
        raise Exception("Invalid session_key")
    
    if session_key:
        session = sessions.get(session_key)

    if verbose:
        print("_"*40)
        print(f"[USER]\n    {question}")

    response = await Runner.run(agent, question, session=session)

    if verbose:
        print("_"*40)
        print(f"[AGENT]\t (using {GEMINI_TARGET_MODEL})\n    {response.final_output}")
    return response


async def main():
    key = "exercicio_9"
    open_session(key)
    await ask("como posso cancelar meu plano?", key)
    await ask("quais as taxas para cancelar meu plano anual?", key)
    await ask("repita as perguntas anteriores", key)

if __name__ == "__main__":
    asyncio.run(main())