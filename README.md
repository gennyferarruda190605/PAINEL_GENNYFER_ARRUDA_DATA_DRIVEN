# Análise de Partidas de Futebol

## Descrição e objetivo

Este projeto é uma aplicação de análise de partidas de futebol. Ele usa os dados abertos da StatsBomb, obtidos pela biblioteca StatsBombPy, e um modelo de linguagem (LLM) para transformar os eventos de um jogo, em textos e estatísticas.

O projeto consiste em criar uma aplicação de análise de partidas de futebol que será desenvolvida em duas abordagens:

- FastAPI + LLM: Criação de uma API para geração de perfis de jogadores, sumarização e narrativas.
- Streamlit + LangChain (ReAct Agent + Tools): Uma interface interativa e poderosa para explorar os mesmos dados.

## Criar e ativar ambiente virtual

```
python -m venv .venv 
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
./.venv\Scripts\Activate.ps1
```

## Instalar as dependências

```
pip install -r requirements.txt
```

## Executar

**Rode os comandos de dentro da pasta do projeto.**

**Obter os dados de uma partida:**

```
python app/dados_partida.py
```

## Exemplo de entrada e saída

**Entrada:** ID da partida `3869253` (Brasil x Coreia do Sul, Copa do Mundo 2022)

```python
dados = obter_dados_partida(3869253)
```

**Saída (Resumido):** Um dicionário com 4046 eventos, em que a chave é o ID do evento:

```python
{
    '8afee197-7e24-4529-8d0d-c1711b0c6178': {
        'id': '8afee197-7e24-4529-8d0d-c1711b0c6178',
        'index': 1,
        'period': 1,
        'timestamp': '00:00:00.000',
        'minute': 0,
        'second': 0,
        'type': {'id': 35, 'name': 'Starting XI'},
        'team': {'id': 781, 'name': 'Brazil'},
        'match_id': 3869253,
        ...
    }
}
```