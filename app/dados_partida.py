from statsbombpy import sb

def obter_dados_partida(id_partida: int):
    """Retorna os dados brutos (eventos) de uma partida.
    Se a partida não for encontrada, retorne um aviso e None"""

    try:
        eventos = sb.events(match_id=id_partida, fmt="dict")
    except Exception:
        print("Erro ao buscar a partida", id_partida)
        return None
    return eventos


def buscar_eventos_principais(id_partida: int):
    """Retorna um texto com o placar e os eventos principais da partida.

    Inclui gols, assistências, cartões e impedimentos. 
    Retorna None se a partida não for encontrada."""
     
    dados = obter_dados_partida(id_partida)

    if dados is None:
        return None

    placar = {}
    penaltis = {}
    eventos_principais = []

    for evento in dados.values():
        tipo = evento["type"]["name"]
        time = evento["team"]["name"]
        jogador = evento.get("player", {}).get("name")
        minuto = evento["minute"] + 1
        chute = evento.get("shot", {}).get("outcome", {}).get("name")
        passe = evento.get("pass", {})
        falta = evento.get("foul_committed", {})
        conduta = evento.get("bad_behaviour", {})
        cartao = falta.get("card") or conduta.get("card")

        if tipo == "Starting XI":
            placar[time] = 0

        elif tipo == "Own Goal For":
            placar[time] += 1
            eventos_principais.append(f"{minuto}' Gol contra a favor de {time}")

        elif tipo == "Pass":
            if passe.get("goal_assist"):
                eventos_principais.append(f"{minuto}' Assistência de {jogador} ({time})")
            elif passe.get("outcome", {}).get("name") == "Pass Offside":
                impedido = passe.get("recipient", {}).get("name")
                eventos_principais.append(f"{minuto}' Impedimento de {impedido} ({time})")

        elif chute == "Goal" and evento["period"] == 5:  
            penaltis[time] = penaltis.get(time, 0) + 1

        elif chute == "Goal":
            placar[time] += 1
            eventos_principais.append(f"{minuto}' Gol de {jogador} ({time})")

        elif tipo == "Offside":
            eventos_principais.append(f"{minuto}' Impedimento de {jogador} ({time})")

        if cartao:
            eventos_principais.append(f"{minuto}' {cartao['name']} para {jogador} ({time})")

    time1, time2 = placar
    linhas = [f"Placar: {time1} {placar[time1]} x {placar[time2]} {time2}"]
    if penaltis:
        linhas.append(f"Disputa de pênaltis: {time1} {penaltis.get(time1, 0)} x {penaltis.get(time2, 0)} {time2}")

    linhas += eventos_principais

    return "\n".join(linhas)


if __name__ == "__main__":
    dados = obter_dados_partida(3869253)
    if dados is not None:
        print("Quantidade de eventos:", len(dados))
        print(buscar_eventos_principais(3869253))
