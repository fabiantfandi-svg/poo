class Hotel:
    def __init__(self, nombre):
        self.nombre = nombre
        self.habitaciones = []

class Habitacion:
    def __init__(self, numero, precio):
        self.numero = numero
        self.precio = precio
        self.disponible = True

class Reserva:
    def __init__(self, habitacion, huesped):
        self.habitacion = habitacion
        self.huesped = huesped
        habitacion.disponible = False

class Huesped:
    def __init__(self, nombre):
        self.nombre = nombre

 
h = Hotel("Plaza")
hab = Habitacion(101, 200)
h.habitaciones.append(hab)
g = Huesped("Ana")
r = Reserva(hab, g)
print(f"{g.nombre} reservó la habitación {hab.numero} en {h.nombre}")
