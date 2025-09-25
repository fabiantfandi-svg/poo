class Rectangulo:
    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto

    def area(self):
        return self.ancho * self.alto

    def perimetro(self):
        return 2 * (self.ancho + self.alto)

    def es_cuadrado(self):
        return self.ancho == self.alto

rect = Rectangulo(5, 10)
print(f"Área: {rect.area()}")
print(f"Perímetro: {rect.perimetro()}")
print(f"¿Es cuadrado?: {'Sí' if rect.es_cuadrado() else 'No'}")