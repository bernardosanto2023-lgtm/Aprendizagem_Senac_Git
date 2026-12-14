def gdf(nota1, nota2, peso1, peso2):
    media =((nota1*peso1)+(nota2*peso2))/(peso1+peso2)
    return media


nota1 = float (input("digite sua primeira nota "))
nota2 = float (input("digite sua segunda nota "))
peso1 = float (input("digite o peso da sua nota "))
peso2 = float (input("digite o peso da sua segunda nota "))

resultado = gdf(nota1,nota2,peso1,peso2)
print(f"a media ponderada é, media: {resultado} ")
