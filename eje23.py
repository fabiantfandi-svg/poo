import random

class Carta:
    def __init__(self, valor, palo):
        self.valor = valor
        self.palo = palo

    def __str__(self):
        return f"{self.valor} de {self.palo}"

class Baraja:
    valores = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
    palos = ["Corazones", "Diamantes", "Tréboles", "Picas"]

    def __init__(self):
        self.cartas = [Carta(v, p) for v in self.valores for p in self.palos]
        random.shuffle(self.cartas)

    def repartir(self, cantidad):
        mano = self.cartas[:cantidad]
        self.cartas = self.cartas[cantidad:]
        return mano

class Mano:
    def __init__(self, cartas):
        self.cartas = cartas

    def mostrar(self):
        return [str(c) for c in self.cartas]

baraja = Baraja()
mano = Mano(baraja.repartir(5))
print("Mano inicial:", mano.mostrar())
