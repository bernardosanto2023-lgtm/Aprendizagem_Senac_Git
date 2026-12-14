numeros = []

print("CADASTRO DE NÚMEROS")

while True:
    numero = int(input("Digite um número positivo (negativo para parar): "))

    if numero < 0:
        break

    numeros.append(numero)

print("\nNúmeros armazenados:", numeros)

x = int(input("Digite um número para pesquisar na lista: "))

if x in numeros:
    print("O número", x, "pertence à lista!")
else:
    print("O número", x, "não pertence à lista!")

vingadores = [
    "Homem de Ferro",
    "Capitão América",
    "Thor",
    "Hulk",
    "Viúva Negra",
    "Gavião Arqueiro"
]

print("\nLISTA INICIAL DOS VINGADORES:")
print(vingadores)


# 2° PASSO - Adicionar Homem-Aranha e descobrir posição do Thor

vingadores.append("Homem-Aranha")

posicao = vingadores.index("Thor")

print("\nPosição do Thor:", posicao)

vingadores.remove("Viúva Negra")
vingadores.remove("Homem de Ferro")

print("\nLISTA APÓS AS BAIXAS:")
print(vingadores)


posicao_capitao = vingadores.index("Capitão América")

vingadores.insert(posicao_capitao + 1, "Professor Xavier")

print("\nLISTA FINAL DOS VINGADORES:")
print(vingadores)
