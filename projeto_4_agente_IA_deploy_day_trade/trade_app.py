# Módulo Especial de Consultoria na Área de Dados com Agentes de IA
# Projeto Prático Para Consultoria na Área de Dados com Agentes de IA
# Deploy de App Para Day Trade Analytics em Tempo Real com Agentes de IA, Groq, DeepSeek e AWS Para Monetização

# Imports
import re
import streamlit as st
import yfinance as yf
import plotly.graph_objects as go
import plotly.express as px
from phi.agent import Agent
from phi.model.groq import Groq
from phi.tools.yfinance import YFinanceTools
from phi.tools.duckduckgo import DuckDuckGo
from dotenv import load_dotenv
import pandas as pd
import logging

from yfinance.exceptions import YFRateLimitError

# Carrega o arquivo de variáveis de ambiente
load_dotenv()

########## Analytics ##########

# Usa o cache de dados do Streamlit para armazenar os resultados da função e evitar reprocessamento
# Define a função que extrai dados históricos de uma ação com base no ticker e período especificado
@st.cache_data
@st.cache_data(ttl=3600, show_spinner=False)
def extrai_dados(
    ticker: str,
    period: str = "6mo"
) -> pd.DataFrame:

    # Padroniza o ticker informado
    ticker = ticker.strip().upper()

    # Extrai os dados históricos
    stock = yf.Ticker(ticker)

    hist = stock.history(period=period)

    # Valida se existem dados
    if hist.empty:
        raise ValueError(
            f"No historical data found for {ticker}."
        )

    # Transforma o índice em uma coluna
    return hist.reset_index()

# Define a função para plotar o preço das ações com base no histórico fornecido
def plot_stock_price(hist, ticker):
    # Cria um gráfico de linha interativo usando Plotly Express
    # O eixo X representa a data e o eixo Y representa o preço de fechamento das ações
    # O título do gráfico inclui o ticker da ação e o período de análise
    fig = px.line(hist, x="Date", y="Close", title=f"{ticker} Preços das Ações (Últimos 6 Meses)", markers=True)
    
    # Exibe o gráfico no Streamlit
    st.plotly_chart(fig)

# Define a função para plotar um gráfico de candlestick com base no histórico fornecido
def plot_candlestick(hist, ticker):

    # Cria um objeto Figure do Plotly para armazenar o gráfico
    fig = go.Figure(

        # Adiciona um gráfico de candlestick com os dados do histórico da ação
        data=[go.Candlestick(x=hist['Date'],        # Define as datas no eixo X
                             open=hist['Open'],     # Define os preços de abertura
                             high=hist['High'],     # Define os preços mais altos
                             low=hist['Low'],       # Define os preços mais baixos
                             close=hist['Close'])]  # Define os preços de fechamento
    )
    
    # Atualiza o layout do gráfico, incluindo um título dinâmico com o ticker da ação
    fig.update_layout(title=f"{ticker} Candlestick Chart (Últimos 6 Meses)")
    
    # Exibe o gráfico no Streamlit
    st.plotly_chart(fig)

# Define a função para plotar médias móveis com base no histórico fornecido
def plot_media_movel(hist, ticker):

    # Calcula a Média Móvel Simples (SMA) de 20 períodos e adiciona ao DataFrame
    hist['SMA_20'] = hist['Close'].rolling(window=20).mean()
    
    # Calcula a Média Móvel Exponencial (EMA) de 20 períodos e adiciona ao DataFrame
    hist['EMA_20'] = hist['Close'].ewm(span=20, adjust=False).mean()
    
    # Cria um gráfico de linha interativo usando Plotly Express
    # Plota os preços de fechamento, a SMA de 20 períodos e a EMA de 20 períodos
    fig = px.line(hist, 
                  x='Date', 
                  y=['Close', 'SMA_20', 'EMA_20'],
                  title=f"{ticker} Médias Móveis (Últimos 6 Meses)",  # Define o título do gráfico
                  labels={'value': 'Price (USD)', 'Date': 'Date'})    # Define os rótulos dos eixos
    
    # Exibe o gráfico no Streamlit
    st.plotly_chart(fig)

# Define a função para plotar o volume de negociação da ação com base no histórico fornecido
def plot_volume(hist, ticker):

    # Cria um gráfico de barras interativo usando Plotly Express
    # O eixo X representa a data e o eixo Y representa o volume negociado
    fig = px.bar(hist, 
                 x='Date', 
                 y='Volume', 
                 title=f"{ticker} Trading Volume (Últimos 6 Meses)")  # Define o título do gráfico
    
    # Exibe o gráfico no Streamlit
    st.plotly_chart(fig)

########## Agentes de IA ##########

# Modelo de linguagem utilizado
MODELO_IA = "openai/gpt-oss-120b"

# Limite de tokens de saída por resposta
MAX_TOKENS = 1024


# Agente Web Search
agente_web_search = Agent(
    name="Web Search Agent",
    role="Search for recent financial news.",
    model=Groq(
        id=MODELO_IA,
        max_tokens=MAX_TOKENS
    ),
    tools=[DuckDuckGo()],
    instructions=[
        "Always respond in English.",
        "Search only for relevant financial news.",
        "Summarize up to 3 recent news articles.",
        "Include reliable sources.",
        "Keep responses concise."
    ],
    show_tool_calls=False,
    markdown=True
)


# Agente Financeiro
agente_financeiro = Agent(
    name="Financial Agent",
    role="Analyze analyst recommendations.",
    model=Groq(
        id=MODELO_IA,
        max_tokens=MAX_TOKENS
    ),
    tools=[
        YFinanceTools(
            stock_price=False,
            analyst_recommendations=True,
            stock_fundamentals=False,
            company_news=False
        )
    ],
    instructions=[
        "Always respond in English.",
        "Focus only on analyst recommendations.",
        "Use concise tables.",
        "Avoid unnecessary details."
    ],
    show_tool_calls=False,
    markdown=True
)


# Agente Orquestrador
multi_ai_agent = Agent(
    team=[
        agente_web_search,
        agente_financeiro
    ],
    model=Groq(
        id=MODELO_IA,
        max_tokens=MAX_TOKENS
    ),
    instructions=[
        "Always respond in English.",
        "Delegate news research to the Web Search Agent.",
        "Delegate analyst recommendations to the Financial Agent.",
        "Avoid repeated searches.",
        "Include reliable sources.",
        "Provide a concise financial summary."
    ],
    show_tool_calls=False,
    markdown=True
)

########## App Web ##########

# Configuração da página do Streamlit
st.set_page_config(page_title="AI Financial Analytics", page_icon=":100:", layout="wide")

# Sidebar instructions
st.sidebar.title("Instructions")

st.sidebar.markdown("""
### How to Use the App:

- Enter the desired stock ticker symbol in the main input field.
- Click the **Analyze** button to retrieve financial data, interactive visualizations, and AI-generated insights.

### Examples of Valid Stock Tickers:

- MSFT (Microsoft)
- TSLA (Tesla)
- AMZN (Amazon)
- GOOG (Alphabet)

More stock tickers can be found here:
https://stockanalysis.com/list/nasdaq-stocks/

### Application Purpose:

This application provides advanced financial analysis of Nasdaq-listed stocks using AI agents powered by OpenAI's GPT-OSS 120B model through the Groq API.

It combines financial data, interactive visualizations, analyst recommendations, and the latest market news to support data-driven decision-making.

The project demonstrates the practical application of Artificial Intelligence, Data Analytics, Process Automation, and Multi-Agent Systems in financial markets.
""")

# Botão de suporte na barra lateral
#if st.sidebar.button("Suporte"):
#    st.sidebar.write("No caso de dúvidas envie e-mail para: suporte@datascienceacademy.com.br")

# Título principal
st.title("📈 AI Financial Analytics")

# Interface principal
st.header("Financial Market Analytics with AI Agents")

# Caixa de texto para input do usuário
ticker = st.text_input("Enter the Stock Ticker Symbol:").upper()

# Se o usuário pressionar o botão, entramos neste bloco
if st.button("Analyze"):

    # Se temos o código da ação (ticker)
    if ticker:

        # Inicia o processamento
        with st.spinner("Retrieving Financial Data. Please Wait..."):
            
            # Obtém os dados
            try:
                hist = extrai_dados(ticker)

            except YFRateLimitError:
                    st.warning(
                        "Yahoo Finance is temporarily limiting requests. "
                        "Please try again later."
                    )
                    st.stop()

            except ValueError as erro:
                    st.warning(str(erro))
                    st.stop()

            except Exception:
                    logging.exception("Error retrieving financial data.")

                    st.error(
                        "Unable to retrieve financial data. "
                        "Please try again later."
                    )
                    st.stop()
            
            # Renderiza um subtítulo
            st.subheader("AI-Generated Analysis")
            
           # Executa o time de Agentes de IA
            ai_response = multi_ai_agent.run(
                f"Analyze {ticker}. "
                "Summarize analyst recommendations and up to "
                "3 recent financial news articles. "
                "Include sources. "
                "Respond in English using up to 250 words."
            )

            # Remove informações técnicas da resposta dos agentes
            clean_response = re.sub(
                r"(Running:[\s\S]*?\n\n)|(^transfer_task_to_finance_ai_agent.*\n?)",
                "",
                ai_response.content,
                flags=re.MULTILINE
            ).strip()
            
            # Imprime a resposta
            st.markdown(clean_response)

            # Renderiza os gráficos
            st.subheader("Data Visualization")
            plot_stock_price(hist, ticker)
            plot_candlestick(hist, ticker)
            plot_media_movel(hist, ticker)
            plot_volume(hist, ticker)
    else:
        st.error("Invalid ticker. Please enter a valid stock symbol.")


# Fim




