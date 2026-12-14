class Funcionario:
    def __init__(self, nome, salario_base):
        self.nome = nome
        self.salario_base = salario_base

    def calcular_salario(self):
        return self.salario_base


class Gerente(Funcionario):
    def calcular_salario(self):
        return self.salario_base + 1000


class Vendedor(Funcionario):
    def __init__(self, nome, salario_base, comissao):
        super().__init__(nome, salario_base)
        self.comissao = comissao

    def calcular_salario(self):
        return self.salario_base + self.comissao


class Estagiario(Funcionario):
    def calcular_salario(self):
        return self.salario_base


funcionarios = []

while True:
    print("\n--- CADASTRO DE FUNCIONÁRIOS ---")
    print("1 - Gerente")
    print("2 - Vendedor")
    print("3 - Estagiário")
    print("0 - Finalizar cadastro")

    opcao = input("Escolha o tipo de funcionário: ")

    if opcao == "0":
        break

    nome = input("Digite o nome: ")
    salario = float(input("Digite o salário base: "))

    if opcao == "1":
        funcionario = Gerente(nome, salario)

    elif opcao == "2":
        comissao = float(input("Digite o valor da comissão: "))
        funcionario = Vendedor(nome, salario, comissao)

    elif opcao == "3":
        funcionario = Estagiario(nome, salario)

    else:
        print("Opção inválida!")
        continue

    funcionarios.append(funcionario)
    print("Funcionário cadastrado com sucesso!")

print("\n--- FOLHA DE PAGAMENTO ---")

for funcionario in funcionarios:
    print("Nome:", funcionario.nome)
    print("Salário: R$", funcionario.calcular_salario())
    print("--------------------------")