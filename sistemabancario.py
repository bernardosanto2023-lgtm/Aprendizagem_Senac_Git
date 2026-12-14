class BancoMaster:
    def __init__(self):
        self.saldo = 0

    def consultar_saldo(self):
        print(f"Seu saldo é: R$ {self.saldo:.2f}")

    def depositar(self, valor):
        self.saldo += valor
        print("Depósito realizado!")

    def sacar(self, valor):
        if valor <= self.saldo:
            self.saldo -= valor
            print("Saque realizado!")
        else:
            print("Saldo insuficiente!")


conta = BancoMaster()

conta.depositar(100)
conta.consultar_saldo()