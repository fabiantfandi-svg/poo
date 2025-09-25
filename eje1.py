class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def presentarse(self):
        print(f"Hola, soy {self.nombre}, un {self.especie} de {self.edad} años.")


mascota1 = Mascota("Luna", "perro", 4)
mascota2 = Mascota("Milo", "gato", 2)
mascota3 = Mascota("Kiwi", "loro", 1)

mascota1.presentarse()
mascota2.presentarse()
mascota3.presentarse()