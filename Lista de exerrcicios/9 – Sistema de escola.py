class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade


class Aluno(Pessoa):
    def __init__(self, nome, idade, matricula, nota):
        super().__init__(nome, idade)
        self.matricula = matricula
        self.nota = nota

    def apresentar(self):
        print("Aluno:", self.nome)
        print("Matrícula:", self.matricula)
        print("Nota:", self.nota)


class Professor(Pessoa):
    def __init__(self, nome, idade, disciplina, salario):
        super().__init__(nome, idade)
        self.disciplina = disciplina
        self.salario = salario

    def apresentar(self):
        print("Professor:", self.nome)
        print("Disciplina:", self.disciplina)
        print("Salário:", self.salario)


class Coordenador(Pessoa):
    def __init__(self, nome, idade, setor, salario):
        super().__init__(nome, idade)
        self.setor = setor
        self.salario = salario

    def apresentar(self):
        print("Coordenador:", self.nome)
        print("Setor:", self.setor)
        print("Salário:", self.salario)


pessoas = [
    Aluno("Lucas", 18, "1001", 9),
    Professor("Maria", 35, "Matemática", 4000),
    Coordenador("João", 40, "Ensino", 5000)
]

for pessoa in pessoas:
    pessoa.apresentar()
    print("----------------")