import math

class Forma:
    def area(self):
        pass

    def perimetro(self):
        pass

class Poligono(Forma):
    pass

class Triangulo(Poligono):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return (self.base * self.altura) / 2

    def perimetro(self):
        return self.base * 3  

class Cuadrado(Poligono):
    def __init__(self, lado):
        self.lado = lado

    def area(self):
        return self.lado ** 2

    def perimetro(self):
        return self.lado * 4

class Pentagono(Poligono):
    def __init__(self, lado):
        self.lado = lado

    def area(self):
        return (5 * self.lado ** 2) / (4 * math.tan(math.pi/5))

    def perimetro(self):
        return self.lado * 5

formas = [Triangulo(10, 5), Cuadrado(4), Pentagono(6)]
for f in formas:
    print(f"Área: {f.area():.2f}, Perímetro: {f.perimetro():.2f}")
