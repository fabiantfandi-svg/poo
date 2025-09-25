class Paquete:
    def __init__(self, codigo):
        self.codigo = codigo

class Vehiculo:
    def __init__(self, placa):
        self.placa = placa

class Ruta:
    def __init__(self, origen, destino):
        self.origen = origen
        self.destino = destino

class Almacen:
    def __init__(self, nombre):
        self.nombre = nombre
 
p = Paquete("PK001")
v = Vehiculo("XYZ-123")
r = Ruta("Bogotá", "Cali")
a = Almacen("Central")
print(f"Paquete {p.codigo} enviado en {v.placa} de {r.origen} a {r.destino}")
