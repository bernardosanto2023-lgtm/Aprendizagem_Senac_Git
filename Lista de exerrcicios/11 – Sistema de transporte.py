class Transporte:
    def __init__(self, capacidade, velocidade_maxima):
        self.capacidade = capacidade
        self.velocidade_maxima = velocidade_maxima


class Onibus(Transporte):
    def iniciar_viagem(self):
        print("O ônibus está iniciando a viagem pelas estradas.")


class Aviao(Transporte):
    def iniciar_viagem(self):
        print("O avião está iniciando o voo.")


class Navio(Transporte):
    def iniciar_viagem(self):
        print("O navio está iniciando a viagem pelo mar.")


def realizar_viagem(transporte):
    transporte.iniciar_viagem()


transportes = [
    Onibus(40, 120),
    Aviao(200, 900),
    Navio(500, 60)
]

for transporte in transportes:
    realizar_viagem(transporte)