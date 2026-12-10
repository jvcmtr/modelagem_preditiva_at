import asyncio
from agents import Agent, ModelSettings, Runner, function_tool

from constants import CONTEXT_DB_PATH
from context_db import ContextDB, TrocaDeMensagens

from config_agente import MODEL_INSTRUCTION, model, ask, open_session
from agente_api import call_churn_api_predict
from saida_estruturada_assincrona import RespostaCancelamento
from topics_classifier import classify_topics, TopicosEnum

db = ContextDB()

agent_contexto = Agent(
    name="TeleConnectChurnAgent_ex13",
    instructions=MODEL_INSTRUCTION,
    model=model,
    tools=[call_churn_api_predict],
    model_settings=ModelSettings(tool_choice="auto"),
    tool_use_behavior="run_llm_again",
    output_type=RespostaCancelamento,
)

async def ask_with_context(question: str, session_key: str | None = None, verbose: bool = False, agent=agent_contexto) -> RespostaCancelamento:

    # Classifica o contexto da mensagem
    topicos = await classify_topics(question)

    # Procura por mensagens relevantes dentre as ultimas 10 mensagens
    trocas = db.get_by_session(session_key, limit=10)

    # Dentre elas, filtra as 3 que tem topicos relevantes
    trocas = [x for x in trocas if any(existe in x.topicos for existe in topicos) ]
    trocas = trocas[:3]
    
    # Agrega ao corpo da pergunta
    context = "\n-----------\nHISTORICO DE INTERAÇÕES:\n"
    for t in trocas:
        dt = {"pergunta":t.pergunta, "resposta":t.resposta}
        context += f"{dt}"
    full_question = context + "\n-----------\nNOVA PERGUNTA:\n" + question 

    # Consulta o agente      (passamos None para a session key pois já estamos persistindo em outro banco)
    response = await ask(full_question, session_key=None, verbose=verbose, agent=agent)

    # Salva interação no banco
    db.save_exchange(TrocaDeMensagens(
        session_key=session_key,
        pergunta=question, 
        resposta=response.final_output.resposta,
        topicos=topicos
    ))

    return response.final_output


async def main():
    key = "exercicio_12"

    # Fazendo perguntas para contruir mensagens no contexto
    # await ask_with_context("antes de concluir o pedido, o atendente pode oferecer desconto?", key )
    # await ask_with_context("Um cliente paga um plano mensal de 80 reais, qual o risco dele cancelar o plano?", key )
    # await ask_with_context("O Cliente se chama joao victor, tem plano mensal, e dois dependentes", key )
    # await ask_with_context("Quais são as multas de um cliente que cancela o plano anual?", key )

    print("Realizando pergunta com contexto:")
    resp = await ask_with_context("Quais são as multas de um cliente que cancela o plano anual?", key, verbose=True )


if __name__ == "__main__":
    asyncio.run(main())