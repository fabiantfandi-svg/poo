import random

class Accion:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def fluctuar(self):
        self.precio *= random.uniform(0.9, 1.1)

class Portafolio:
    def __init__(self):
        self.acciones = []

class Transaccion:
    def __init__(self, accion, cantidad, tipo):
        self.accion = accion
        self.cantidad = cantidad
        self.tipo = tipo

class Mercado:
    def __init__(self):
        self.acciones = []
 
a = Accion("Apple", 150)
a.fluctuar()
print(f"Acción {a.nombre} ahora vale {a.precio:.2f}")
