from dados_partida import buscar_eventos_principais
from resumo_partida import carregar_modelo

ESTILOS = {
    "formal": "Use linguagem formal e objetiva, como um boletim oficial, sem gírias.",
    "humoristico": "Seja bem engraçado: use piadas, comparações divertidas e expressões de torcedor, sem ofender ninguém.",
    "tecnico": "Use vocabulário tático e explique como cada gol e cartão alterou a situação da partida.",
}


def narrar_partida(id_partida: int, estilo: str):
    """Retorna a narração da partida no estilo escolhido."""

    if estilo not in ESTILOS:
        print("Estilo inválido. Escolha:", ", ".join(ESTILOS))
        return None

    eventos = buscar_eventos_principais(id_partida)
    if eventos is None:
        return None

    modelo = carregar_modelo(temperatura=0.5)
    resposta = modelo.invoke(
        f"""
        Você é um narrador de futebol. Narre a partida em português,
        em texto corrido, seguindo a ordem dos minutos, com no máximo 200 palavras.
        {ESTILOS[estilo]}
        Não some nem conte gols ou assistências por jogador.
        Não invente lances, use somente os dados abaixo.
        {eventos}"""
    )

    if not resposta.content.strip():
        return "O modelo retornou uma narração vazia."

    return resposta.content


if __name__ == "__main__":
    estilo = input("Estilo formal, humoristico ou tecnico: ").strip().lower()
    print(narrar_partida(3869253, estilo))