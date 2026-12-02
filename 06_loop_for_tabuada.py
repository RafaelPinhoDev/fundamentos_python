# Projeto Loop for - Tabuada
# Autor: Rafael Pinho

import streamlit as st

numero = st.number_input("Digite um número: ")

if st.button('Calcular'):
    for i in range(1,11):
        st.success(f'{numero} x {i} = {numero*i}')
    