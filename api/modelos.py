from pydantic import BaseModel
from typing import Literal

class ResumoEntrada(BaseModel):
    id_partida: int
    

class ResumoSaida(BaseModel):
    id_partida: int
    resumo: str


class PerfilEntrada(BaseModel):
    id_partida: int
    nome: str


class PerfilSaida(BaseModel):
    nome: str
    time: str
    minutos_jogados: int
    passes: int
    finalizacoes: int
    desarmes: int
    gols: int


class NarracaoEntrada(BaseModel):
    id_partida: int
    estilo: Literal["formal", "humoristico", "tecnico"]


class NarracaoSaida(BaseModel):
    id_partida: int
    estilo: str
    narracao: str