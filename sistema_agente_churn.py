import asyncio
from datetime import datetime

from saida_estruturada_assincrona import RespostaCancelamento
from memoria import ask_with_context, db

WIDTH = 80

def print_title(text="", subtext=""):
    print('_'*WIDTH)
    print(text.upper().center(WIDTH))
    if subtext:
        print(f"{subtext.center(WIDTH)}")

def print_time(time = None, spacer="-"):
    if not time:
        time = datetime.now()
    str = f' [ {time.strftime("%d/%m %H:%M")} ] '
    print(str.center(WIDTH, spacer))

def print_user_question(question=""):
    if not question:
        return input("[USER] ")
    print(f"[USER] {question}")

def print_response(response, fonts=[]):
    print(f"[AGENT]\n    {response}")
    #if fonts:
    #    print(f"fontes: {fonts}")

def init_session():
    print("[SYSTEM] Digite o codigo da sua antiga sessão ou crie uma nova: ")
    session_key = print_user_question()

    print_title(f"CHAT", session_key)
    previous = db.get_by_session(session_key, limit=10)

    if not previous:
        print_time()
        print("[AGENT] O que deseja saber ?")
        return session_key

    for p in previous:
        print_user_question(p.pergunta)
        print_response(p.resposta)
        print_time(p.criado_em)
    
    return session_key


async def main():
    print("-- TeleConnect")
    print_title("Sistema agente chrurn", "Agente criado para dar suporte ao time de retenção")

    session = init_session()
    
    try:
        while True:
            question = print_user_question()
            print()
            response = await ask_with_context(question, session)
            print_response(response.resposta, response.fontes_utilizadas)
            print_time()

    except KeyboardInterrupt:
        print()
    except Exception as e:
        print()
        print(f"[ERRO] Um erro ocorreu durante a execução do programa:\n {e} ")
    finally:
        print_title("~", "Finalizando programa...")
        print(f"[SYSTEM] Caso deseje recuperar sua sessão, utilize a seguinte chave:")
        print(" " + session)
        print_time()
        print()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Execução finalizada")
    