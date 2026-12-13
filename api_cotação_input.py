#autora: Taís de Jesus Rodrigues
#projeto: uso de dicionario no consumo de API

#requisição HTTP - GET
import requests

#entrada de dados
reais = float(input("digite o valor em reais: "))


#acesso a URL
url = f"https://economia.awesomeapi.com.br/last/USD-BRL"
resposta = requests.get(url)
dados = resposta.json()
# variaveis das moedas
valor_dolar = dados['USDBRL']['bid']


#print
print(f"cotação atual do dolar: {valor_dolar}")

#conversão
dolares = reais / float(valor_dolar)
print(f'R$ {reais} equivalem a U$ {dolares:.2f}')