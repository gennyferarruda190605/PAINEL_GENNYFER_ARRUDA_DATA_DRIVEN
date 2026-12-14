import json
from dados_partida import obter_dados_partida


def criar_perfil_jogador(id_partida: int, nome: str):
    """Retorna o perfil de um jogador na partida, ou None se não for encontrado."""
    
    dados = obter_dados_partida(id_partida)
    if dados is None:
        return None

    nomes = {i["player"]["name"] for i in dados.values() if "player" in i}
    encontrados = [n for n in nomes if nome.lower() in n.lower()]

    if len(encontrados) != 1:
        print("Jogadores encontrados com esse nome:", encontrados)
        return None
    
    nome = encontrados[0]

    passes = 0
    finalizacoes = 0
    desarmes = 0
    gols = 0
    time = None
    entrada = None
    saida = None
    ultimo_minuto = 0

    for evento in dados.values():

        if evento["period"] == 5:  # A disputa de pênaltis estava induzindo a dados incorretos, como acrescentando gols, tempo e finalizações
            continue

        tipo = evento["type"]["name"]
        jogador = evento.get("player", {}).get("name")
        minuto = evento["minute"]
        ultimo_minuto = max(ultimo_minuto, minuto)

        if tipo == "Starting XI":
            titulares = [i["player"]["name"] for i in evento["tactics"]["lineup"]]
            if nome in titulares:
                entrada = 0

        if tipo == "Substitution" and evento["substitution"]["replacement"]["name"] == nome:
            entrada = minuto

        if jogador != nome:
            continue

        time = evento["team"]["name"]

        if tipo == "Substitution":
            saida = minuto

        if tipo == "Pass":
            passes += 1

        elif tipo == "Shot":
            finalizacoes += 1
            if evento["shot"]["outcome"]["name"] == "Goal":
                gols += 1

        elif evento.get("duel", {}).get("type", {}).get("name") == "Tackle":
            desarmes += 1

    if saida is None:
        saida = ultimo_minuto

    tempo_jogo = saida - entrada if entrada is not None else 0

    return {
        "nome": nome,
        "time": time,
        "minutos_jogados": tempo_jogo,
        "passes": passes,
        "finalizacoes": finalizacoes,
        "desarmes": desarmes,
        "gols": gols
    }


if __name__ == "__main__":
    perfil = criar_perfil_jogador(3869253, "Neymar")
    if perfil is not None:
        print(json.dumps(perfil, indent=2, ensure_ascii=False))