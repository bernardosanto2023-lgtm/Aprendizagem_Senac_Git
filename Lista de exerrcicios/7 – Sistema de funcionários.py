class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario


class FuncionarioCLT(Funcionario):
    def calcular_pagamento(self):
        return self.salario * 0.90


class FuncionarioPJ(Funcionario):
    def calcular_pagamento(self):
        return self.salario * 1.15


clt = FuncionarioCLT("Carlos", 3000)
pj = FuncionarioPJ("Marcos", 3000)

print("CLT:", clt.nome, "- R$", clt.calcular_pagamento())
print("PJ:", pj.nome, "- R$", pj.calcular_pagamento())