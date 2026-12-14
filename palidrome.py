def verificar_palavra(palavra):

    if len(palavra) < 3:
        return "?"

    elif palavra == palavra[::-1]:
        return "S"

    else:
        return "N"


palavra = input("Digite uma palavra: ")

resultado = verificar_palavra(palavra)

print(resultado)