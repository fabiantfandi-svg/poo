class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

class Planta:
    def __init__(self, especie):
        self.especie = especie

class Ambiente:
    def __init__(self, tipo):
        self.tipo = tipo

class CadenaAlimenticia:
    def __init__(self, depredador, presa):
        self.depredador = depredador
        self.presa = presa
 
a = Animal("León")
p = Animal("Cebra")
rel = CadenaAlimenticia(a, p)
print(f"{rel.depredador.nombre} se alimenta de {rel.presa.nombre}")
