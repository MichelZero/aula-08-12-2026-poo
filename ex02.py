# autor: Michel
# data: 08/12/2026

class Pagamento:
  def processar(self, valor):
    print("Processando pagamento!")
    
# 1 - Cartão
class Cartao(Pagamento):
  def processar(self, valor):
    print(f"Pagamento de R$ {valor:.2f} realizado com o cartão!")

# 2 - Pix
class Pix(Pagamento):
  def processar(self, valor):
    print(f"Pagamento de R$ {valor:.2f} realizado com Pix!")

# 3 - Dinheiro
class Dinheiro(Pagamento):
  def processar(self, valor):
    print(f"Pagamento de R$ {valor:.2f} realizado com Dinheiro!")

###########################################################
pagamentos = [Cartao(), Pix(), Dinheiro()]
valores = [50.00, 60.00, 90.13]

for pagamento, valor in zip(pagamentos, valores):
  pagamento.processar(valor)