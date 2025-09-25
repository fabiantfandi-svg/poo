class Avatar:
    def __init__(self, nombre):
        self.nombre = nombre

class Mundo:
    def __init__(self, nombre):
        self.nombre = nombre

class Objeto:
    def __init__(self, nombre):
        self.nombre = nombre

class Interaccion:
    def __init__(self, avatar, objeto):
        self.avatar = avatar
        self.objeto = objeto
 
a = Avatar("Player1")
m = Mundo("CyberWorld")
o = Objeto("Espada")
i = Interaccion(a, o)
print(f"{a.nombre} interactúa con {o.nombre} en {m.nombre}")
