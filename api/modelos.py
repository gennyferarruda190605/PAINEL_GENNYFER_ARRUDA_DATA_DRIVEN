from pydantic import BaseModel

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