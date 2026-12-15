# Análise de Partidas de Futebol

## Descrição e objetivo

Este projeto é uma aplicação de análise de partidas de futebol. Ele usa os dados abertos da StatsBomb, obtidos pela biblioteca StatsBombPy, e um modelo de linguagem (LLM) para transformar os eventos de um jogo, em textos e estatísticas.

O projeto consiste em criar uma aplicação de análise de partidas de futebol que será desenvolvida em duas abordagens:

- FastAPI + LLM: Criação de uma API para geração de perfis de jogadores, sumarização e narrativas.
- Streamlit + LangChain (ReAct Agent + Tools): Uma interface interativa e poderosa para explorar os mesmos dados.


## Funcionalidades

- **Dados da partida:** Busca os eventos da StatsBomb a partir do ID.
- **Eventos principais:** Placar, gols, assistências, cartões, impedimentos e disputa de pênaltis.
- **Sumarização:** Resumo da partida em texto, escrito por uma LLM.
- **Narração personalizada:** Nos estilos formal, humorístico e técnico.
- **Perfil do jogador:** Minutos jogados, passes, finalizações, desarmes e gols.
- **API com FastAPI:** Endpoints de resumo, narração e perfil do jogador, com validação por Pydantic.
- **Interface com Streamlit:** Filtro de eventos, gráficos e comparação entre times e jogadores.
- **Agente ReAct com LangChain:** Responde perguntas sobre a partida consultando os dados.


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

## Configurar a chave da Groq

Crie uma chave em <https://console.groq.com/keys>. Depois crie um arquivo ``.env`` na raiz do projeto:

```
GROQ_API_KEY=sua_chave
```

## Executar

**Rode os comandos de dentro da pasta do projeto.**

**Obter os dados e eventos principais de uma partida:**

```
python app/dados_partida.py
```

**Gerar o resumo da partida:**

```
python app/resumo_partida.py
```

**Perfil de um Jogador:**

```
python app/perfil_jogador.py
```

**API com as FastAPI:**

```
uvicorn api.main:app --reload
```

**Narração personalizada:**

```
python app/narracao_personalizada.py
```

Estilos: `formal`, `humoristico` e `tecnico`. Também disponível em `POST /match_narration`.

**Interface com Streamlit:**

```
python -m streamlit run app/pagina.py
```
A página tem quatro abas: Eventos da partida (filtro, comparação entre os times, narração e resumo), Perfil do jogador, Comparar jogadores e Agente (perguntas sobre a partida).

**Agente ReAct com LangChain:**

```
python app/agente.py
```


## Exemplo de entrada e saída

### **Eventos da partida - Dados Brutos (Dicionário)**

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

### **Eventos principais**

**Entrada:** ID da partida `3869253` (Brasil x Coreia do Sul, Copa do Mundo 2022)

```python
texto = buscar_eventos_principais(3869253)
```

**Saída:**

```
Quantidade de eventos: 4046
Placar: {'Brazil': 4, 'South Korea': 1}
1' Impedimento de Gue-Sung Cho (South Korea)
5' Impedimento de Heung-Min Son (South Korea)
6' Impedimento de Gue-Sung Cho (South Korea)
7' Gol de Vinícius José Paixão de Oliveira Júnior (Brazil)
13' Gol de Neymar da Silva Santos Junior (Brazil)
29' Assistência de Thiago Emiliano da Silva (Brazil)
29' Gol de Richarlison de Andrade (Brazil)
36' Assistência de Vinícius José Paixão de Oliveira Júnior (Brazil)
36' Gol de Lucas Tolentino Coelho de Lima (Brazil)
44' Yellow Card para Woo-Young Jung (South Korea)
68' Impedimento de Gue-Sung Cho (South Korea)
76' Gol de Seung-Ho Paik (South Korea)
80' Impedimento de Gue-Sung Cho (South Korea)
```

### **Sumarização com LLM**

**Entrada:** ID da partida `3869253` (Brasil x Coreia do Sul, Copa do Mundo 2022)

```python
resumo = resumir_partida(3869253)
```

**Saída:**

```
O Brasil venceu a Coreia do Sul por 4 a 1, em um duelo marcado por várias infrações e um gol decisivo. O primeiro gol veio aos 7 minutos, quando Vinícius José Paixão de Oliveira Júnior marcou para o time brasileiro. 
No 13º minuto, Neymar da Silva Santos Junior ampliou a vantagem, seguido de um assistente de Thiago Emiliano da Silva que culminou no gol de Richarlison de Andrade aos 29 minutos. 
Lucas Tolentino Coelho de Lima completou a sequência de gols aos 36 minutos, com assistência de Vinícius José Paixão de Oliveira Júnior.  

A partida também contou com cinco impedimentos, todos cometidos pela Coreia do Sul, e um cartão amarelo para Woo-Young Jung aos 44 minutos. 
O único gol da Coreia do Sul veio aos 76 minutos, quando Seung-Ho Paik marcou, mas não foi suficiente para mudar o resultado. A partida terminou com o placar final de 4 a 1 a favor do Brasil.
```

A resposta da LLM pode variar a cada execução.


### **Perfil de jogador**


**Entrada:** ID da partida `3869253` (Brasil x Coreia do Sul, Copa do Mundo 2022) e nome do Jogador `Neymar`

```python
jogador_perfil = criar_perfil_jogador(3869253, "Neymar")
```

**Saída:**

```json
{
  "nome": "Neymar da Silva Santos Junior",
  "time": "Brazil",
  "minutos_jogados": 80,
  "passes": 46,
  "finalizacoes": 3,
  "desarmes": 0,
  "gols": 1
}
```

### **Agente ReAct com LangChain**

**Entrada:** Quem deu mais passes na partida?

**Saída:**

```
O jogador que realizou mais passes na partida (id 3869253) foi **Thiago Emiliano da Silva**, com **86 passes**.
```

**Entrada:** Qual jogador teve mais finalizações no primeiro tempo?

**Saída:**

```
No primeiro tempo, Neymar da Silva Santos Junior e Hee‑Chan Hwang foram os jogadores que tiveram mais finalizações, ambos com **3** cada
```

### **API com FastAPI**
Documentação interativa: <http://127.0.0.1:8000/docs>

**POST /match_summary**

Gera um resumo de uma partida, escrito por uma LLM.

**Entrada:**

```json
{
 "id_partida": 3869253
 }
```

**Saída (resumida):**

```json
{
 "id_partida": 3869253, 
 "resumo": "O Brasil venceu a Coreia do Sul por 4 a 1..."
 }
```
Partida não encontrada retorna o erro `404`

**POST /player_profile**

Retorna as estatísticas de um jogador em uma partida.

**Entrada:**

```json
{
 "id_partida": 3869253, 
 "nome": "Neymar"
 }
```

**Saída:**

```json
{
 "nome": "Neymar da Silva Santos Junior", 
 "time": "Brazil", 
 "minutos_jogados": 80, 
 "passes": 46, 
 "finalizacoes": 3, 
 "desarmes": 0, 
 "gols": 1
 }
```

Partida ou jogador não encontrado retorna o erro `404`. Dados em formato inválido retornam `422`.

**POST /match_narration**

Narra a partida no estilo escolhido. Estilos: `formal`, `humoristico` e `tecnico`.

**Entrada:**

```json
{
 "id_partida": 3869253, 
 "estilo": "humoristico"
 }
```

**Saída (resumida):**

```json
{
  "id_partida": 3869253,
  "estilo": "humoristico",
  "narracao": "No primeiro minuto, o juiz já dá o toque de “não, não, não” ao Gue‑Sung Cho, que tenta a clássica “impedimento de fim de semana” e fica mais enrolado que a linha de chegada de um piquenique..."
}
```