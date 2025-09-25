class Vehiculo:
    def __init__(self, placa):
        self.placa = placa

class Ruta:
    def __init__(self, origen, destino, horario):
        self.origen = origen
        self.destino = destino
        self.horario = horario

class Pasajero:
    def __init__(self, nombre):
        self.nombre = nombre

 
bus = Vehiculo("ABC-123")
ruta = Ruta("Bogotá", "Medellín", "08:00")
p = Pasajero("Juan")
print(f"{p.nombre} viaja en bus {bus.placa} de {ruta.origen} a {ruta.destino} a las {ruta.horario}")
