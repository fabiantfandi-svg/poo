import math

class Circulo:
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return math.pi * self.radio ** 2

    def circunferencia(self):
        return 2 * math.pi * self.radio

    def es_igual(self, otro_circulo):
        return self.radio == otro_circulo.radio

c1 = Circulo(5)
c2 = Circulo(7)
print(f"Área c1: {c1.area():.2f}")
print(f"Circunferencia c1: {c1.circunferencia():.2f}")
print(f"¿c1 y c2 tienen el mismo radio?: {'Sí' if c1.es_igual(c2) else 'No'}")