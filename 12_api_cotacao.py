#Projeto: Cotação Moeda
#Autor: Rafael Souza de Pinho


# Requisição HTTP - GET
import requests 

# Acesso a URL
url = f'https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL,BTC-BRL'
resposta = requests.get(url)
dados = resposta.json()

#Variáveis das moedas
valor_dolar = dados['USDBRL']['bid']
valor_euro = dados['EURBRL']['bid']
valor_bitcoin = dados['BTCBRL']['bid']

#Print
print("COTAÇÕES")
print(f"Dólar: {valor_dolar}")
print(f"Euro: {valor_euro}")
print(f"Bitcoin: {valor_bitcoin}")
