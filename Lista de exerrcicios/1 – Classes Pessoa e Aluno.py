class Pessoa:
    def __init__(self, nome, idade, cpf):
        self.nome = nome
        self.idade = idade
        self.cpf = cpf


class Aluno(Pessoa):
    def __init__(self, nome, idade, cpf, matricula):
        super().__init__(nome, idade, cpf)
        self.matricula = matricula

    def exibir_dados(self):
        print("Nome:", self.nome)
        print("Idade:", self.idade)
        print("CPF:", self.cpf)
        print("Matrícula:", self.matricula)


aluno = Aluno("Carlos", 20, "12345678900", "2026001")
aluno.exibir_dados()