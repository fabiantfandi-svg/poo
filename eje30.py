class Personaje:
    def __init__(self, nombre, vida=100):
        self.nombre = nombre
        self.vida = vida
        self.experiencia = 0

    def atacar(self, otro, daño):
        otro.vida -= daño
        self.experiencia += 10

class Habilidad:
    def __init__(self, nombre, poder):
        self.nombre = nombre
        self.poder = poder

class Item:
    def __init__(self, nombre, efecto):
        self.nombre = nombre
        self.efecto = efecto

p1 = Personaje("Guerrero")
p2 = Personaje("Orco", 80)
p1.atacar(p2, 20)
print(f"{p2.nombre} vida: {p2.vida}, {p1.nombre} XP: {p1.experiencia}")
