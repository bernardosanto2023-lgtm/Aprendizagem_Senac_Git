class Animal:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade


class Cachorro(Animal):
    def emitir_som(self):
        print(self.nome, "faz: Au au!")


class Gato(Animal):
    def emitir_som(self):
        print(self.nome, "faz: Miau!")


class Calopsita(Animal):
    def emitir_som(self):
        print(self.nome, "faz: Piu piu!")


animais = [
    Cachorro("Rex", 3),
    Gato("Mimi", 2),
    Calopsita("Lola", 1)
]

for animal in animais:
    animal.emitir_som()