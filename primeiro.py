# autora : Taís de Jesus Rodrigues
# projeto : IMC

nome = input("Digite o seu nome: ")
peso = float(input("Digite seu peso: "))
altura = float(input("Digite sua altura: "))
imc = peso / (altura * altura)
print("seu IMC é: ", imc)
print(f"senhor (a) {nome} seu peso é {peso} e seu IMC é: {imc: .2f}")
if imc < 18.5: 
    print("Abaixo do peso normal")
elif imc <=24.9:
    print("Peso normal")
elif imc <=29.9:
    print("sobrepeso")
elif imc <=34.9:
    print("obesidade I")
elif imc <=39.9:
    print("obesidade II")
else:
    print("obesidade III")

