
class Pagamento:
    def processar_pagamento(self):
        pass


class PagamentoPix(Pagamento):
    def processar_pagamento(self):
        print("Pagamento realizado via PIX!")


class PagamentoCartao(Pagamento):
    def processar_pagamento(self):
        print("Pagamento realizado via cartão!")


class PagamentoBoleto(Pagamento):
    def processar_pagamento(self):
        print("Boleto gerado com sucesso!")


pagamentos = [
    PagamentoPix(),
    PagamentoCartao(),
    PagamentoBoleto()
]

for pagamento in pagamentos:
    pagamento.processar_pagamento()