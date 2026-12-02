# While Loop - Fatorial
# Autor: Rafael Souza de Pinho

import streamlit as st

st.title('FATORIAL')


numero = st.number_input('Digite o número desejado: ')
fatorial = 1

if st.button('Calcular fatorial'):
    while numero > 0:
        #Exemplo de fatorial: 6! =  6*5*4*3*2*1
        fatorial = fatorial * numero
        numero = numero - 1
        #print(f'variável número: {numero} | Fatorial: {fatorial}')

    st.success(f'O valor do fatorial é {fatorial}')
    
    