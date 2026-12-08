# autor: Michel
# data: 08/12/2026

# Exercício 3 - Meios de transporte


#
# Crie uma classe base Transporte com o método mover().
# Implemente nas classes Carro, Aviao e Barco.
# Percorra uma lista de transportes e apresente como cada um se movimenta.


class Transporte:
    def mover(self):
        print("O transporte está se movendo")


class Carro(Transporte):
    def mover(self):
        print("O carro está andando pela estrada")


class Aviao(Transporte):
    def mover(self):
        print("O avião está voando pelo céu")


class Barco(Transporte):
    def mover(self):
        print("O barco está navegando pelo mar")


transportes = [Carro(), Aviao(), Barco()]

for transporte in transportes:
    transporte.mover()