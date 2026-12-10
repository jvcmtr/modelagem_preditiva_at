import os
import asyncio
import requests
from pydantic import BaseModel, Field
from agents import Agent, ModelSettings, Runner, function_tool

from config_agente import MODEL_INSTRUCTION, model, ask, open_session
from saida_estruturada_assincrona import RespostaCancelamento
from constants import *
from CustomerChurnModels import *

API_PREDICT_URL = f"http://{API_HOST}:{API_PORT}/predict" 

@function_tool
def call_churn_api_predict(dados: CustomerChurn) -> dict:
    try:
        resp = requests.post(
            API_PREDICT_URL,
            json=dados.model_dump(exclude_none=True),
            timeout=5,
        )
        resp.raise_for_status()
        data = resp.json()
        return { "status": "ok", "data": data }

    except Exception as e:
        return {"status": "erro", "details": f"Falha ao consultar API de churn: {e}"}


agent_api_tool = Agent(
    name="TeleConnectChurnAgent_ex12",
    instructions=MODEL_INSTRUCTION,
    model=model,
    tools=[call_churn_api_predict],
    model_settings=ModelSettings(tool_choice="auto"),
    tool_use_behavior="run_llm_again",
    output_type=RespostaCancelamento,
)

async def ask_with_tool(question: str, session_key: str | None = None, verbose: bool = False) -> RespostaCancelamento:
    # Delega para implementação base
    response = await ask(question, session_key, verbose, agent_api_tool)
    return response.final_output

async def main():
    session_key = "exercicio_12"
    open_session(session_key)
    print("AGENTE COM FERRAMENTA BEM CONFIGURADA:")
    print("_"*40)

    print(f"[PERGUNTA]: posso cancelar meu plano anual?")
    response = await ask_with_tool("posso cancelar meu plano anual?", session_key, verbose=False)
    print(f"[RESPOSTA]: {response}")
    print()
    print(f"[PERGUNTA]: Um cliente paga um plano mensal de 80 reais, qual o risco dele cancelar o plano?")
    response = await ask_with_tool("Um cliente paga um plano mensal de 80 reais, qual o risco dele cancelar o plano?", session_key, verbose=False)
    print(f"[RESPOSTA]: {response}")

    session_key = "exercicio_12_agente_malconfigurado"
    open_session(session_key)
    print("_"*40)
    print("AGENTE COM FERRAMENTA MAL CONFIGURADA:")
    print("_"*40)

    agent_api_tool.model_settings = ModelSettings(tool_choice="required") # Faz com que sempre chame a tool
    agent_api_tool.tool_use_behavior = "stop_on_first_tool" # Faz com que retorne apos a chamada da tool
    agent_api_tool.output_type = None   # Removendo a coerção no tipo de output

    print(f"[PERGUNTA]: posso cancelar meu plano anual?")
    response = await ask_with_tool("posso cancelar meu plano anual?", session_key, verbose=False)
    print(f"[RESPOSTA]: {response}")
    print()
    print(f"[PERGUNTA]: Um cliente paga um plano mensal de 80 reais, qual o risco dele cancelar o plano?")
    response = await ask_with_tool("Um cliente paga um plano mensal de 80 reais, qual o risco dele cancelar o plano?", session_key, verbose=False)
    print(f"[RESPOSTA]: {response}")


if __name__ == "__main__":
    asyncio.run(main())