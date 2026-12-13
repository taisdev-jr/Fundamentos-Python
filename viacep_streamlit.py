# autora Tais de jesusu rodrigues 
#projeto - moeda

#requisição https - GET 
import requests
import streamlit as st

#input de dados no CEP
st.title("busca cep")

cep = st.number_input("Digite seu CEP(somente números):")
#acesso a URL
if st.button('buscar'):
    url = f'https://viacep.com.br/ws/{cep:.0f}/json/'
    resposta = requests.get(url)
    dados = resposta.json()
    #print

    st.success(f"rua: {dados['logradouro']}")
    st.success(f"bairro: {dados['bairro']}")
    st.success(f"cidade: {dados['localidade']}")
    st.success(f"uf: {dados['uf']}")