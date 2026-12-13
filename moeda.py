#autora: Taís de Jesus Rodrigues
#projeto: uso de dicionario no consumo de API

#requisição HTTP - GET
import requests

#acesso a URL
url = f"https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL,BTC-BRL"
resposta = requests.get(url)
dados = resposta.json()

#dolar_dig = float(input("digite o valor do dólar: "))
#euro_dig = float(input("digite o valor do euro: "))
#bitcoin_dig = float(input("digite o valor do bitcoin: "))

variavel_dolar = dados['USDBRL']['bid']
variavel_euro = dados['EURBRL']['bid']
variavel_bitcoin = dados['BTCBRL']['bid']
