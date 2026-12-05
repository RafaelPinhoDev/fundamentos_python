# Projeto: API Cotação com Try
# Autor: Rafael Souza de Pinho

# Requisição HTTP - GET
import requests 

# Funçãp para concultar a cotação do dólar
def consultar_dolar():
    url = f'https://economia.awesomeapi.com.br/last/USD-BRL'
    resposta = requests.get(url)
    resposta.raise_for_status()
    dados = resposta.json()
    valor_dolar = dados['USDBRL']['bid']
    return valor_dolar

#Função para converter reais em dólares
def converter_moeda(reais, valor_dolar):
    dolares = reais / float(valor_dolar)
    return dolares

try:
    # Entrada de dados
    reais = float(input('Digite um valor em Reais: '))

    if reais <0:
        print("Valor Inválido, digite um valor positivo")
    else:
        valor_dolar = consultar_dolar()
        dolares = converter_moeda(reais, valor_dolar)
        
        print('\n-----COTAÇÃO DO DOLAR------')
        print(f"Cotação atual do dólar: {valor_dolar}")
        print('\n-----CONVERSÃO DO DOLAR------')
        print(f'R$ {reais:.2f} equivalem a U$: {dolares:.2f}')
except ValueError:
    print('ERRO!! Digite um valor numérico válido!')
except requests.RequestException:
    print('ERRO!!! Não foi possível consultar a cotação do dólar')