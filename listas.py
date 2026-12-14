
lista = []

while True:
    numero = int(input("Digite um número: "))

    if numero < 0:
        break

    lista.append(numero)

x = int(input("Digite o número X: "))

if x in lista:
    print("O número pertence à lista!")
else:
    print("O número não pertence à lista!")