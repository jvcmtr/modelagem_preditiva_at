from pydantic import BaseModel, Field
from agents import Agent, function_tool
import asyncio

from config_agente import MODEL_INSTRUCTION, model, ask, open_session
from saida_estruturada_assincrona import RespostaCancelamento
from CustomerChurnModels import *


@function_tool
def simular_risco_churn(dados: CustomerChurn) -> dict:
    risco = 0.5

    if dados.contract is not None:
        if dados.contract == ContractEnum.MONTH_TO_MONTH:
            risco += 0.1
        elif dados.contract in (ContractEnum.ONE_YEAR, ContractEnum.TWO_YEAR):
            risco -= 0.1

    if dados.tenure is not None:
        if dados.tenure < 6:
            risco += 0.1
        elif dados.tenure >= 24:
            risco -= 0.1

    if dados.monthly_charges is not None:
        if dados.monthly_charges >= 75:
            risco += 0.1
        elif dados.monthly_charges <= 50:
            risco -= 0.1

    if dados.payment_method is not None:
        if dados.payment_method in (PaymentMethodEnum.ELECTRONIC_CHECK, PaymentMethodEnum.MAILED_CHECK):
            risco += 0.1
        elif dados.payment_method in (PaymentMethodEnum.CREDIT_CARD_AUTOMATIC, PaymentMethodEnum.BANK_TRANSFER_AUTOMATIC):
            risco -= 0.1

    nivel = "alto" if risco >= 0.7 else ("medio" if risco >= 0.5 else "baixo")

    return {
        "risco_churn": risco,
        "nivel_risco": nivel,
        "campos_utilizados": dados.model_dump(exclude_none=True)
    }



agent_churn_simulado = Agent(
    name="TeleConnectChurnAgent_ex11",
    instructions=MODEL_INSTRUCTION,
    model=model,
    tools=[simular_risco_churn],
    output_type=RespostaCancelamento,
)

async def ask_with_tool(question: str, session_key: str | None = None, verbose: bool = True) -> RespostaCancelamento:
    # Delega para implementação base
    response = await ask(question, session_key, verbose, agent_churn_simulado)
    return response.final_output




async def main():
    key = "exercicio_11"
    open_session(key)
    await ask_with_tool("como posso cancelar meu plano?", key)
    await ask_with_tool("Um cliente paga um plano mensal de 80 reais, qual o risco dele cancelar o plano?", key)
    await ask_with_tool("E se este cliente tivesse um plano anual e seja cliente a mais de dois anos?", key)

if __name__ == "__main__":
    asyncio.run(main())