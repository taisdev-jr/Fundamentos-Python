# autora: Taís de Jesus Rodrigues
# projeto: Consumo de API com streamlit

# importação das bibliotecas
import streamlit as st
import requests

# configuração da página
st.title("💵 Cotação do Dólar")
st.write("consulte a cotação atual e converta reais em dólares")

# consulta a cotação do dólar
url = f"https://economia.awesomeapi.com.br/last/USD-BRL"
resposta = requests.get(url)
dados = resposta.json()

valor_dolar = float(dados["USDBRL"]["bid"])

# exibe a cotação
st.metric("Cotação atual do dólar", f"R${valor_dolar:.2f}")

# entrada do valor em reais
reais = st.number_input("Digite o valor em reais (R$): ", min_value=0.0, step=1.0)

# conversão
if st.button("converter"):
    dolares = reais / valor_dolar
    st.success(f"o valor R$ {reais:.2f} equivalem a U$ {dolares:.2f}")
