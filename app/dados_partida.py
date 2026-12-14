from statsbombpy import sb

def obter_dados_partida(id_partida: int):
    try:
        eventos = sb.events(match_id=id_partida, fmt="dict")
    except Exception:
        print("Erro ao buscar a partida", id_partida)
        return None
    print(f" --- Partida ID: {id_partida} --- ")
    return eventos


if __name__ == "__main__":
    dados = obter_dados_partida(3869253)
    if dados is not None:
        print("Quantidade de linhas e colunas:", dados.shape)
        print(dados.columns)
        print(dados.head(10))