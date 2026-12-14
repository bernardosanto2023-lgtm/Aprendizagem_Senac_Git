class ContaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, valor):
        self.saldo += valor
        print("Depósito realizado!")

    def sacar(self, valor):
        if valor <= self.saldo:
            self.saldo -= valor
            print("Saque realizado!")
        else:
            print("Saldo insuficiente!")


class ContaCorrente(ContaBancaria):
    def sacar(self, valor):
        if valor <= self.saldo + 500:
            self.saldo -= valor
            print("Saque realizado na conta corrente!")
        else:
            print("Limite excedido!")


class ContaPoupanca(ContaBancaria):
    def render_juros(self):
        self.saldo += self.saldo * 0.05
        print("Juros de 5% adicionados!")

    def sacar(self, valor):
        if valor <= self.saldo:
            self.saldo -= valor
            print("Saque realizado na poupança!")
        else:
            print("Saldo insuficiente!")


corrente = ContaCorrente("Carlos", 1000)
poupanca = ContaPoupanca("Maria", 2000)

corrente.depositar(200)
corrente.sacar(1400)

poupanca.render_juros()
poupanca.sacar(500)

print("Saldo corrente:", corrente.saldo)
print("Saldo poupança:", poupanca.saldo)
