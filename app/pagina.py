import pandas as pd
import streamlit as st
from dados_partida import buscar_eventos_principais, obter_dados_partida
from perfil_jogador import criar_perfil_jogador
from resumo_partida import resumir_partida
from narracao_personalizada import narrar_partida
from agente import perguntar_agente

st.set_page_config(page_title="Análise de Futebol", layout="wide")
st.title("⚽ Análise de Partidas de Futebol")

# ID da partida
st.subheader("ID da Partida")
id_partida = int(st.number_input("Digite o ID", value=3869253))

dados = obter_dados_partida(id_partida)
if dados is None:
    st.error("Partida não encontrada. Tente outro ID.")
    st.stop()


tab1, tab2, tab3, tab4 = st.tabs(["Eventos partida📋", "Perfil Jogador👤", "Comparar Jogadores👥", "Agente🤖"])

with tab1:
    # Principais eventos
    st.header("Principais eventos da Partida 📋⏱️")
    eventos = []
    for linha in buscar_eventos_principais(id_partida).split("\n"):

        if linha.startswith(("Placar", "Disputa")):
            st.subheader(linha)

        else:
            minuto, evento = linha.split(" ", 1)
            eventos.append({"Minuto": minuto, "Evento": evento})

    df_eventos = pd.DataFrame(eventos)


    # Filtro de eventos
    filtros = {
        "Todos": "",
        "Gols": "Gol ",
        "Cartões": "Card|Second Yellow",
        "Assistências": "Assistência",
        "Impedimentos": "Impedimento"
    }
    filtro = st.selectbox("Filtrar eventos", list(filtros))
    st.dataframe(df_eventos[df_eventos["Evento"].str.contains(filtros[filtro])], hide_index=True)
    st.divider()


    # Comparação entre os times
    st.header("Comparação dos times 📊")
    times = {}
    for evento in dados.values():
        if evento["period"] == 5:
            continue

        time = evento["team"]["name"]
        if time not in times:
            times[time] = {"Gols": 0, "Finalizações": 0, "Desarmes": 0, "Faltas": 0, "Passes": 0}

        tipo = evento["type"]["name"]
        if tipo == "Pass":
            times[time]["Passes"] += 1
        elif tipo == "Shot":
            times[time]["Finalizações"] += 1
            if evento["shot"]["outcome"]["name"] == "Goal":
                times[time]["Gols"] += 1
        elif tipo == "Own Goal For":
            times[time]["Gols"] += 1
        elif tipo == "Foul Committed":
            times[time]["Faltas"] += 1
        elif evento.get("duel", {}).get("type", {}).get("name") == "Tackle":
            times[time]["Desarmes"] += 1

    df_times = pd.DataFrame(times)
    grafico1, grafico2 = st.columns([2, 1])
    grafico1.bar_chart(df_times.drop("Passes"), stack=False)
    grafico2.bar_chart(df_times.loc[["Passes"]], stack=False)
    st.divider()


    # Narração personalizada
    st.header("Narração da partida 🎙️")
    estilos = {"Formal": "formal", "Humorístico": "humoristico", "Técnico": "tecnico"}
    estilo = st.selectbox("Estilo da narração", list(estilos))
    chave_narracao = f"narracao_{id_partida}_{estilo}"

    if st.button("Gerar narração"):
        with st.spinner("Gerando a narração..."):
            st.session_state[chave_narracao] = narrar_partida(id_partida, estilos[estilo])

    if chave_narracao in st.session_state:
        st.write(st.session_state[chave_narracao])
    st.divider()


    # Resumo da partida
    st.header("Resumo da partida 💬")
    chave = f"resumo_{id_partida}"

    if st.button("Gerar resumo"):
        with st.spinner("Gerando o resumo..."):
            st.session_state[chave] = resumir_partida(id_partida)

    if chave in st.session_state:
        st.write(st.session_state[chave])



with tab2:

    # Perfil do jogador
    st.header("Perfil do jogador👤⚡")
    nomes = sorted({i["player"]["name"] for i in dados.values() if "player" in i})
    nome = st.selectbox("Jogador", nomes)
    perfil = criar_perfil_jogador(id_partida, nome)

    if perfil is None:
        st.warning("Não foi possível criar o perfil desse jogador.")

    else:
        st.subheader(f"{perfil['nome']} ({perfil['time']})")
        colunas = st.columns(5)
        colunas[0].metric("Minutos", perfil["minutos_jogados"])
        colunas[1].metric("Passes", perfil["passes"])
        colunas[2].metric("Finalizações", perfil["finalizacoes"])
        colunas[3].metric("Desarmes", perfil["desarmes"])
        colunas[4].metric("Gols", perfil["gols"])

        estatisticas = ["passes", "finalizacoes", "desarmes", "gols"]
        st.bar_chart(pd.Series({nome_coluna: perfil[nome_coluna] for nome_coluna in estatisticas}))



with tab3:

    # Comparação entre dois jogadores
    st.header("Comparação de jogadores 👥📊")
    coluna1, coluna2 = st.columns(2)
    jogador1 = coluna1.selectbox("Primeiro jogador", nomes)
    jogador2 = coluna2.selectbox("Segundo jogador", nomes, index=1)

    if jogador1 == jogador2:
        st.info("Escolha dois jogadores diferentes.")

    else:
        perfil1 = criar_perfil_jogador(id_partida, jogador1)
        perfil2 = criar_perfil_jogador(id_partida, jogador2)

        if perfil1 is None or perfil2 is None:
            st.warning("Não foi possível comparar esses jogadores.")

        else:
            comparacao = pd.DataFrame([perfil1, perfil2]).set_index("nome")
            st.bar_chart(comparacao[["passes", "finalizacoes", "desarmes", "gols"]].T, stack=False)
            st.dataframe(comparacao)



with tab4:

    # Agente ReAct
    st.header("Pergunte sobre a partida 🤖")
    pergunta = st.text_input("Pergunta", placeholder="Quem deu mais passes na partida?")

    if st.button("Perguntar") and pergunta:
        with st.spinner("O agente está consultando os dados..."):
            st.write(perguntar_agente(id_partida, pergunta))