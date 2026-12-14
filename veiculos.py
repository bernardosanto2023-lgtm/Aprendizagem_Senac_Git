class Veiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def andar(self):
        print("O veículo está andando!")


class Carro(Veiculo):
    def buzinar(self):
        print("Biiii! Biiii!")


meu_carro = Carro("Toyota", "Corolla")

print(meu_carro.marca)
print(meu_carro.modelo)

meu_carro.andar()
meu_carro.buzinar()