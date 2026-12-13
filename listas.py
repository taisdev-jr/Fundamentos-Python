#autora: Taís de Jesus Rodrigues 
#projeto listas

#lista de desejos
#             0            1        2        3
desejos = ["dinheiro" , "carro" , "ps5" , "viagem"]
print(desejos)

# adicionar um item na lista
desejos.append("mac")
print(desejos)

# alterar o conteúdo de uma posição
# mudar o carro para uma bmw
desejos[1]="bmw"
print(desejos)

#deletar um item da lista
#excluir bmw
del desejos[1]
print(desejos)

#inserir um novo desejo na posição 1
desejos.insert(1, "dodge")
print(desejos)

#ordenar a lista
desejos.sort()
print(desejos)