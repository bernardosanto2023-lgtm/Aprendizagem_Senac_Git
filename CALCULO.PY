def menor_numero(lista):
    menor = lista[0]

    for numero in lista:
        if numero < menor:
            menor = numero

    return menor

numeros = []

quantidade = int(input("Quantos números deseja digitar? "))

for i in range(quantidade):
    numero = int(input("Digite um número: "))
    numeros.append(numero)

resultado = menor_numero(numeros)

print("O menor número digitado foi:", resultado)