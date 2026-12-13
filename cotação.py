#autora: taís de jesus rodrigues
#projeto: uso de dicionario no consumo de API

#requisição HTTP - GET
import requests


#acesso a URL
url = f"https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL,BTC-BRL"
resposta = requests.get(url)
dados = resposta.json()
# variaveis das moedas
valor_dolar = dados['USDBRL']['bid']
valor_euro = dados['EURBRL']['bid']
valor_bitcoin = dados['BTCBRL']['bid']


#print
print(f"cotação do dolar: {valor_dolar}")
print(f"cotação do euro: {valor_euro}")
print(f"cotação do bitcoin: {valor_bitcoin}")
