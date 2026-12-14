import math

class FormaGeometrica:
    def calcular_area(self):
        pass


class Quadrado(FormaGeometrica):
    def __init__(self, lado):
        self.lado = lado

    def calcular_area(self):
        return self.lado * self.lado


class Retangulo(FormaGeometrica):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcular_area(self):
        return self.base * self.altura


class Circulo(FormaGeometrica):
    def __init__(self, raio):
        self.raio = raio

    def calcular_area(self):
        return math.pi * self.raio ** 2


formas = [
    Quadrado(5),
    Retangulo(4, 6),
    Circulo(3)
]

for forma in formas:
    print("Área:", round(forma.calcular_area(), 2))
