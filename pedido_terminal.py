#autora: Taís de Jesus Rodrigues
#projeto: E-commerce básico

# lista de produtos
produtos = [
    # tupla de produtos
    #    0          1
    ('Iphone' , 10000.00),
    ('Samsung' , 1500.00),
    ('Pelicula' , 100.00),
    ('capinha' , 80.00),
]

pedido = []

# mostrar produtos
def mostrar_produtos():
    for i,produto in enumerate (produtos):
        print(f'{i+1} - {produto[0]} - R$ {produto[1]}')

# adicionar produtos
def adicionar():
    mostrar_produtos()
    codigo =  int(input('Digite o número do produto: ')) -1

    if 0 <= codigo < len(produtos):
        pedido.append(produtos[codigo])
    else:
        print('produto inválido')

# excluir produto
def excluir():
    mostrar_pedido()
    codigo = int(input('Digite o número do produto: ')) -1
 
    if 0 <= codigo < len(pedido):
         pedido.pop(produtos[codigo])
    else:
         print('produto inválido')
 

#mostrar pedido
def mostrar_pedido():
    total = 0
    for i,produto in enumerate (pedido):
        print(f'{i+1} - {produto[0]} - R$ {produto[1]}')
        total += produto[1]
    print(f'total:R$ {total:.2f}')

# menu principal
while True:
    print('\n=== LOJA VIRTUAL ===')
    print('1 - ver produtos')
    print('2 - adicionar produto')
    print('3 - excluir produto')
    print('4 - ver pedido')
    print('5 - finalizar pedido')
    print('0 - sair')

    opcao = input("Escolha a opção desejada: ")

    if opcao == "1":
        mostrar_produtos()
    elif opcao == "2":
        adicionar()
    elif opcao == "3":
        excluir()
    elif opcao == "4":
        mostrar_pedido()
    elif opcao == "5":
        print('==== pedido finalizado ====')
        mostrar_pedido()
        break
    elif opcao == "0":
        print('Saindo da loja')
        break
    else:
        print('Opção inválida')