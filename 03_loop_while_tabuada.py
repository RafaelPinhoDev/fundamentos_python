# Loop While - Tabuada
#Autor: Rafael Souza de Pinho

import streamlit as st

tabuada = st.number_input('Informe a tabuada desejada: ')
i = 1

if st.button('Calcular Tabuada'):
    while i <= 10:
        st.success(f'{tabuada} x {i} = {tabuada * i}')
        i = i + 1
    