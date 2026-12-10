import asyncio
from pydantic import BaseModel
from agents import Agent, Runner
from config_agente import MODEL_INSTRUCTION, model, ask


class RespostaCancelamento(BaseModel):
    resposta: str
    is_pergunta_recorrente: bool
    fontes_utilizadas: list[str]

    def __str__(self):
        return self.resposta

typed_agent = Agent(
    name="TeleConnectChurnAgent_ex10",
    instructions=MODEL_INSTRUCTION,
    model=model,
    output_type=RespostaCancelamento,
)

async def ask_structured(question: str, session_key: str | None = None, verbose: bool = False) -> RespostaCancelamento:
    # Delega para implementação base
    response = await ask(question, session_key, verbose, typed_agent)
    return response.final_output


async def main():
    perguntas = [
        "como posso cancelar?",
        "posso cancelar meu plano anual?",
        "antes de concluir o pedido, o atendente pode oferecer desconto?",
    ]
    resultados = await asyncio.gather(*(ask_structured(q) for q in perguntas))
    for r in resultados:
        print(r.model_dump_json(indent=2))

if __name__ == "__main__":
    asyncio.run(main())