#Loop For
#Autor: Rafael Pinho

import streamlit as st

numero = st.number_input('Digite o número desejado: ')
fatorial = 1

if st.button('Calcular fatorial'):
    for i in range(1,numero+1):
        fatorial = fatorial * i
        st.success(f'O Fatorial é {fatorial}')
   