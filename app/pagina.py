import pandas as pd
import streamlit as st
from dados_partida import buscar_eventos_principais, obter_dados_partida
from perfil_jogador import criar_perfil_jogador
from resumo_partida import resumir_partida


st.title("⚽ Análise de Partidas de Futebol")

# ID da partida
st.subheader("ID da Partida")
id_partida = int(st.number_input("Digite o ID", value=3869253))

dados = obter_dados_partida(id_partida)
if dados is None:
    st.error("Partida não encontrada. Tente outro ID.")
    st.stop()
st.divider()


# Principais eventos
st.header("Principais eventos da Partida 📋⏱️")
eventos = []
for linha in buscar_eventos_principais(id_partida).split("\n"):

    if linha.startswith(("Placar", "Disputa")):
        st.subheader(linha.replace("{", "").replace("}", "").replace("'", ""))

    else:
        minuto, evento = linha.split(" ", 1)
        eventos.append({"Minuto": minuto, "Evento": evento})

st.dataframe(pd.DataFrame(eventos), hide_index=True)
st.divider()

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
st.divider()


# Resumo da partida
st.header("Resumo da partida 💬")
chave = f"resumo_{id_partida}"

if st.button("Gerar resumo"):
    with st.spinner("Gerando o resumo..."):
        st.session_state[chave] = resumir_partida(id_partida)

if chave in st.session_state:
    st.write(st.session_state[chave])