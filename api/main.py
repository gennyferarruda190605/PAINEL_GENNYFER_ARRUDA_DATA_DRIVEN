from fastapi import FastAPI, HTTPException
from api.modelos import PerfilEntrada, PerfilSaida, ResumoEntrada, ResumoSaida
from app.resumo_partida import resumir_partida
from app.perfil_jogador import criar_perfil_jogador
import sys

sys.path.append("app")

app = FastAPI(
    title="Análise de Partidas de Futebol",
    description="API que usa dados da StatsBomb para resumir partidas e criar perfis de jogadores.",
)


@app.post("/match_summary", response_model=ResumoSaida, summary="Resumo da partida")
def match_summary(dados: ResumoEntrada):
    """Gera um resumo da partida, escrito por uma LLM.

    Informe o **id_partida** (exemplo: 3869253).
    Retorna erro 404 se a partida não for encontrada.
    """
    resumo = resumir_partida(dados.id_partida)
    if resumo is None:
        raise HTTPException(status_code=404, detail="Partida não encontrada. Tente outro ID.")
    return {"id_partida": dados.id_partida, "resumo": resumo}


@app.post("/player_profile", response_model=PerfilSaida, summary="Perfil do jogador")
def player_profile(dados: PerfilEntrada):
    """Retorna as estatísticas de um jogador em uma partida.

    Informe o **id_partida** e o **nome** do jogador (exemplo: 3869253, "Neymar").
    Traz minutos jogados, passes, finalizações, desarmes e gols.
    Retorna erro 404 se a partida ou o jogador não for encontrado, ou se o nome servir para mais de um jogador.
    """
    perfil = criar_perfil_jogador(dados.id_partida, dados.nome)
    if perfil is None:
        raise HTTPException(status_code=404, detail="Partida ou jogador não encontrado. Tente outro ID ou nome.")
    return perfil