import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from dados_partida import buscar_eventos_principais

load_dotenv()

def carregar_modelo(temperatura: float = 0):
    """Cria o modelo de linguagem da Groq."""
    return ChatOpenAI(
        model="openai/gpt-oss-20b",
        api_key=os.environ["GROQ_API_KEY"],
        base_url="https://api.groq.com/openai/v1",
        temperature=temperatura,
        use_responses_api=False,
        reasoning_effort="low",
        max_tokens=4000
    )

def resumir_partida(id_partida: int):
    """Retorna um resumo da partida escrito pela LLM."""

    eventos = buscar_eventos_principais(id_partida)
    if eventos is None:
        return None

    modelo = carregar_modelo()
    
    # Mudei os prompts durante os testes, em alguns casos, devolvia a lista de todos os dados e inventava números de alguns eventos
    resposta = modelo.invoke(
        f"""
        Você é um jornalista esportivo. Escreva uma notícia curta sobre a partida,
        em português, em texto corrido, com 2 parágrafos e no máximo 120 palavras.
        É proibido usar listas, tópicos ou título.
        Conte o placar, os gols, as assistências e os cartões.
        Não some nem conte gols ou assistências por jogador.
        Use somente os dados abaixo.
        {eventos}"""
    )

    # Nos testes, o modelo começou a retornar um resumo vazio
    if not resposta.content.strip():
        print(resposta.response_metadata)
        return "O modelo retornou um resumo vazio."

    return resposta.content


if __name__ == "__main__":
    print(resumir_partida(3869253))