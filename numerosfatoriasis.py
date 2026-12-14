numero = int(input("Digite um numero inteiro: "))

fatorial = 1

if numero < 0:
    print("Nao existe fatorial de numero negativo.")
else:
    while numero > 1:
        fatorial = fatorial * numero
        numero = numero - 1

    print("O fatorial e:", fatorial)