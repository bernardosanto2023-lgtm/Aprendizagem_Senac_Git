class Instrumento:
    def tocar(self):
        pass


class Violao(Instrumento):
    def tocar(self):
        print("O violão está tocando cordas.")


class Piano(Instrumento):
    def tocar(self):
        print("O piano está tocando teclas.")


class Bateria(Instrumento):
    def tocar(self):
        print("A bateria está tocando tambores.")


instrumentos = [
    Violao(),
    Piano(),
    Bateria()
]

for instrumento in instrumentos:
    instrumento.tocar()