# autor: Michel
# data: 08/12/2026


# Exercício 1 - Figuras geométricas
#
# Crie uma classe base Figura com o método calcular_area().
# Implemente nas classes Quadrado, Retangulo e Circulo.
# Armazene diferentes figuras em uma lista e calcule a área de todas.



class Figura:
  def calcular_area(self):
    return 0
  
class Quadrado(Figura):
  def __init__(self, lado):
    self.lado = lado
    
  def calcular_area(self):
    # self.lado ** 2
    return self.lado * self.lado 
  
class Retangulo(Figura):
  def __init__(self, base, altura):
      self.base = base
      self.altura = altura

  def calcular_area(self):
        return self.base * self.altura
      
class Circulo(Figura):
    def __init__(self, raio):
        self.raio = raio

    def calcular_area(self):
        return 3.1415 * self.raio * self.raio
      
################################################
# figuras = [Quadrado(3), Retangulo(2,6), Circulo(3)]
q1 = Quadrado(3)
r1 = Retangulo(3,4)
c1 = Circulo(3)
figuras = [q1, r1, c1]
for i in figuras:
  print(f"Area: {i.calcular_area():.2f}")