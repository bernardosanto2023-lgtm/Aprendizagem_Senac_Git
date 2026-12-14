class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco


class ProdutoFisico(Produto):
    def __init__(self, nome, preco, peso):
        super().__init__(nome, preco)
        self.peso = peso

    def calcular_preco_final(self):
        return self.preco * 1.10


class ProdutoDigital(Produto):
    def __init__(self, nome, preco, tamanho_arquivo):
        super().__init__(nome, preco)
        self.tamanho_arquivo = tamanho_arquivo

    def calcular_preco_final(self):
        return self.preco * 1.05


produtos = [
    ProdutoFisico("Teclado", 100, 0.5),
    ProdutoFisico("Mouse", 50, 0.2),
    ProdutoDigital("E-book", 30, "10 MB"),
    ProdutoDigital("Curso online", 200, "2 GB")
]

for produto in produtos:
    print("Produto:", produto.nome)
    print("Preço final: R$", round(produto.calcular_preco_final(), 2))
    print("----------------------")