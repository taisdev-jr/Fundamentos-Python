#autora: Taís de Jesus Rodrigues
#projeto: uso de dicionario no consumo de API

#requisição HTTP - GET
import requests

#fução para consultar a cotação do dólar
def consultar_dolar():
    url = f"https://economia.awesomeapi.com.br/last/USD-BRL"
    resposta = requests.get(url ,timeout=10)
    resposta.raise_for_status
    dados = resposta.json()

    # variaveis das moedas
    valor_dolar = dados['USDBRL']['bid']

    return valor_dolar

 # função para converter reais em dólares
def converter_moeda(reais, valor_dolar):
    dolares = reais / float(valor_dolar)
    return dolares

try:
    #entrada de dados
    reais = float(input("digite o valor em reais: "))

    if reais < 0:
        print("valor invalido. digite valor positivo")
    else:
        valor_dolar = consultar_dolar()
        dolares = converter_moeda(reais, valor_dolar)

    print('/n------ COTAÇÃO DO DÓLAR ------')
    print(f"cotação atual do dolar: {valor_dolar}")

    print('/n------ COTAÇÃO DO DÓLAR ------')
    print(f'R$ {reais:.2F} equivalem a U$ {dolares:.2f}')
except ValueError: 
    print('ERRO!!! digite um valor numérico válido!')
except requests.RequestException:
    print('erro: não foi possível consultar a cotação do dólar!')