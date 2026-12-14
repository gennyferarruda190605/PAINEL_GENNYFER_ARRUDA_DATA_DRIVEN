from langchain.agents import create_agent
from langchain.tools import tool
from dados_partida import obter_dados_partida
from perfil_jogador import criar_perfil_jogador
from resumo_partida import carregar_modelo


@tool
def consultar_eventos(id_partida: int, tipo: str, tempo: int = 0):
    """Conta os eventos de cada jogador na partida.
    Tipo: passe, finalizacao, gol ou cartao.
    Tempo: 1 (primeiro), 2 (segundo) ou 0 (partida toda)."""

    contagem = {}
    eventos = obter_dados_partida(id_partida)

    if eventos is None:
        return "Partida não encontrada."

    for evento in eventos.values():
        if evento["period"] == 5 or (tempo != 0 and evento["period"] != tempo):
            continue

        nome_tipo = evento["type"]["name"]
        gol = evento.get("shot", {}).get("outcome", {}).get("name") == "Goal"
        cartao = (evento.get("foul_committed", {}).get("card") 
                  or evento.get("bad_behaviour", {}).get("card"))

        if ((tipo == "passe" and nome_tipo == "Pass")
                or (tipo == "finalizacao" and nome_tipo == "Shot")
                or (tipo == "gol" and gol)
                or (tipo == "cartao" and cartao)):
            
            jogador = evento["player"]["name"]
            contagem[jogador] = contagem.get(jogador, 0) + 1

    ordem = sorted(contagem, key=contagem.get, reverse=True)
    linhas = [f"{jogador}: {contagem[jogador]}" for jogador in ordem]
    return "\n".join(linhas)


@tool
def comparar_jogadores(id_partida: int, jogador1: str, jogador2: str):
    """Compara as estatísticas de dois jogadores na partida."""

    perfil1 = criar_perfil_jogador(id_partida, jogador1)
    perfil2 = criar_perfil_jogador(id_partida, jogador2)
    return f"{perfil1}\n{perfil2}"



def criar_agente(id_partida: int):
    """Cria o agente para a partida escolhida."""

    agente = create_agent(
        model=carregar_modelo(),
        tools=[consultar_eventos, comparar_jogadores],
        system_prompt=(
            f"""
            Você é um analista de futebol. A partida tem o id_partida: {id_partida}.
            Consulte as ferramentas antes de responder.
            Se houver empate, cite todos. Responda em português."""
        )
    )
    return agente



def perguntar_agente(id_partida: int, pergunta: str):
    """Envia a pergunta ao agente e retorna a resposta."""

    agente = criar_agente(id_partida)
    resultado = agente.invoke({"messages": [{"role": "user", "content": pergunta}]})
    return resultado["messages"][-1].content



if __name__ == "__main__":
    perguntas = [
        "Quem deu mais passes na partida?",
        "Qual jogador teve mais finalizações no primeiro tempo?",
        "Compare Neymar e Richarlison."
    ]

    for pergunta in perguntas:
        print(f"\nPergunta: {pergunta}")
        print("Resposta:", perguntar_agente(3869253, pergunta))