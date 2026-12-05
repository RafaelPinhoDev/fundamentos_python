# Projeto: Consumo de API com Streamlit
# Autor: Rafael Souza de Pinho

# Importação das bibliotecas
import requests
import streamlit as st

#Configuração da página
st.title('💰Cotação do Dólar💰')
st.write('Consulte a cotação atual e coverta Reais em Dólares.') # escreve um texto

#Consulta a cotação do dolar
url = f'https://economia.awesomeapi.com.br/last/USD-BRL'
resposta = requests.get(url)
dados = resposta.json()
valor_dolar = float(dados['USDBRL']['bid'])

#Exibir cotação
st.metric('Cotação atual do dolar', f'R$ {valor_dolar:.2f}') # Metric exibe os dados

#Entrada do valor em reais
reais = st.number_input('Digite o valor em Reais(R$): ', min_value=0.0, step=1.0)


#Realizar conversão
if st.button('Converter'):
    dolares = reais/valor_dolar
    st.success(f'O valor R$ {reais:.2f} equivalem a U$ {dolares:.2f}')
    