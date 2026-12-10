import asyncio
from enum import Enum
from agents import Agent, Runner
from config_agente import model, ask

class TopicosEnum(str, Enum):
    CLIENTE_INFO = "informacoes_do_cliente"
    CHURN = "risco_de_cancelamento"
    RETENCAO = "retencao_de_clientes"
    MULTAS_TAXAS = "multas_e_taxas"
    POLITICAS = "politicas_e_regras"
    OUTROS = "outros"

MODEL_INSTRUCTIONS=f"Classifique a mensagem abaixo em até 3 topicos. Topicos disponiveis: {[r.value for r in TopicosEnum]}]\n"

typed_classifier_agent = Agent(
    name="TeleConnectClassifierAgent",
    instructions=MODEL_INSTRUCTIONS,
    model=model,
    output_type=list[TopicosEnum],
)

async def classify_topics(message):
    return (await ask(message, verbose=False, agent=typed_classifier_agent)).final_output

async def main():
    resp = await classify_topics("antes de concluir o pedido, o atendente pode oferecer desconto?")
    print(f"[PERGUNTA] antes de concluir o pedido, o atendente pode oferecer desconto?")
    print(f"[TOPICOS] {resp}")
    print()

    resp = await classify_topics("Um cliente paga um plano mensal de 80 reais, qual o risco dele cancelar o plano?")
    print(f"[PERGUNTA] Um cliente paga um plano mensal de 80 reais, qual o risco dele cancelar o plano?")
    print(f"[TOPICOS] {resp}")


if __name__ == "__main__":
    asyncio.run(main())