class Veiculo:
    def __init__(self, marca, modelo, ano):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano

    def exibir_informacoes(self):
        print("Marca:", self.marca)
        print("Modelo:", self.modelo)
        print("Ano:", self.ano)


class Carro(Veiculo):
    def __init__(self, marca, modelo, ano, portas):
        super().__init__(marca, modelo, ano)
        self.portas = portas

    def exibir_informacoes(self):
        super().exibir_informacoes()
        print("Portas:", self.portas)


class Moto(Veiculo):
    def __init__(self, marca, modelo, ano, cilindradas):
        super().__init__(marca, modelo, ano)
        self.cilindradas = cilindradas

    def exibir_informacoes(self):
        super().exibir_informacoes()
        print("Cilindradas:", self.cilindradas)


class Caminhao(Veiculo):
    def __init__(self, marca, modelo, ano, capacidade):
        super().__init__(marca, modelo, ano)
        self.capacidade = capacidade

    def exibir_informacoes(self):
        super().exibir_informacoes()
        print("Capacidade de carga:", self.capacidade)


carro = Carro("Toyota", "Corolla", 2024, 4)
moto = Moto("Honda", "CG 160", 2023, 160)
caminhao = Caminhao("Volvo", "FH", 2022, "20 toneladas")

carro.exibir_informacoes()
print()
moto.exibir_informacoes()
print()
caminhao.exibir_informacoes()
