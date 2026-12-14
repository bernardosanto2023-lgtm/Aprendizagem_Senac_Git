class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario


class Gerente(Funcionario):
    def __init__(self, nome, salario, bonus):
        super().__init__(nome, salario)
        self.bonus = bonus

    def exibir_dados(self):
        print("Gerente:", self.nome)
        print("Salário:", self.salario)
        print("Bônus:", self.bonus)


class Desenvolvedor(Funcionario):
    def __init__(self, nome, salario, linguagem_programacao):
        super().__init__(nome, salario)
        self.linguagem_programacao = linguagem_programacao

    def exibir_dados(self):
        print("Desenvolvedor:", self.nome)
        print("Salário:", self.salario)
        print("Linguagem:", self.linguagem_programacao)


g = Gerente("João", 5000, 1000)
d = Desenvolvedor("Pedro", 4000, "Python")

g.exibir_dados()
d.exibir_dados()