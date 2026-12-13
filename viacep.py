#autora taís de jesus rodrigues
#projeto: uso de dicionario no consumo de API

#requisição HTTP - GET
import requests

#input de dados do CEP
cep = input("Digite seu CEP (somente números)")

#acesso a URL
url = f"https://viacep.com.br/ws/{cep}/json/"
resposta = requests.get(url)
dados = resposta.json()

#print
print(f"logradouro: {dados['logradouro']}")
print(f"bairro: {dados['bairro']}")
print(f"localidade: {dados['localidade']}")
print(f"uf: {dados['uf']}")