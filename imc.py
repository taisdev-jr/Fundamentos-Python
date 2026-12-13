#atura: Taís de Jesus Rodrigues
#projeto: IMC
#streamlit
# use import

import streamlit as st

#titulo
st.title("calculadora de IMC")
# ENTRADA DE DADOS
peso = st.number_input("Digite seu peso")
altura = st.number_input("Digite sua altura")

#entrada de dados

#botão
if st.button("Calcular IMC"):
    imc = peso / (altura ** 2) 
    st.success(f"seu imc é: ", imc)

    if imc < 18.5: 
        st.warning("Abaixo do peso normal")
    elif imc <=24.9:
        st.success("Peso normal")
    elif imc <=29.9:
        st.warning("sobrepeso")
    elif imc <=34.9:
        st.warning("obesidade I")
    elif imc <=39.9:
        st.warning("obesidade II")
    else:
        st.error("obesidade III")