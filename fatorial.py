#autora: Taís de Jesus Rodrigues
#projeto: fatorial com loop while

num = int(input("digite um número: "))
fatorial = 1 

while num >0:
    #fatorial de 6! = 6*5*4*3*2*!
    fatorial = fatorial * num 
    num = num -1
    print(f"A variável num vale: {num} e o fatorial vale {fatorial}")