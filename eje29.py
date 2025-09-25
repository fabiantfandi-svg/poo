class Recurso:
    def __init__(self, nombre):
        self.nombre = nombre

class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre

class Reserva:
    def __init__(self, recurso, usuario):
        self.recurso = recurso
        self.usuario = usuario
 
sala = Recurso("Sala de reuniones")
u = Usuario("Pedro")
r = Reserva(sala, u)
print(f"{u.nombre} reservó {r.recurso.nombre}")
