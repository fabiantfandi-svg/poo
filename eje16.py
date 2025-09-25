class Vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def info(self):
        return f"{self.marca} {self.modelo}"

class Carro(Vehiculo):
    def __init__(self, marca, modelo, puertas):
        super().__init__(marca, modelo)
        self.puertas = puertas

    def info(self):
        return f"Carro: {super().info()} ({self.puertas} puertas)"

class Motocicleta(Vehiculo):
    def info(self):
        return f"Motocicleta: {super().info()}"

class Bicicleta(Vehiculo):
    def __init__(self, marca, modelo, tipo):
        super().__init__(marca, modelo)
        self.tipo = tipo

    def info(self):
        return f"Bicicleta {self.tipo}: {super().info()}"


c = Carro("Toyota", "Corolla", 4)
m = Motocicleta("Yamaha", "R3")
b = Bicicleta("Trek", "X200", "Montaña")

print(c.info())
print(m.info())
print(b.info())
