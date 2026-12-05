#Projeto: Uso de dicionário no consumo de API
#Autor: Rafael Souza de Pinho


# Requisição HTTP - GET
import requests 
import streamlit as st

st.title("CONSULTA DE CEP")

# Input de dados do CEP
cep = st.text_input('Digite seu CEP (Somente números): ')

if st.button('Consultar'):
# Acesso a URL
    url_via_cep = f'https://viacep.com.br/ws/{cep}/json/'
    resposta_via_cep = requests.get(url_via_cep)
    dados_via_cep = resposta_via_cep.json()

# Latitude e Longitude
    url_awesome_api = f'https://cep.awesomeapi.com.br/json/{cep}'
    resposta_awesome_api = requests.get(url_awesome_api)
    dados_awesome_api = resposta_awesome_api.json()
    
    

    #Print
    st.success(f"Rua: {dados_via_cep['logradouro']}")
    st.success(f"Bairro: {dados_via_cep['bairro']}")
    st.success(f"Cidade: {dados_via_cep['localidade']}")
    st.success(f"UF: {dados_via_cep['uf']}")
    st.warning(f"Latitude: {dados_awesome_api['lat']}")
    st.warning(f"Longitude: {dados_awesome_api['lng']}")
