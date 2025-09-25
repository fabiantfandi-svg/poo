class Estudiante:
    def __init__(self, nombre, edad, calificaciones):
        self.nombre = nombre
        self.edad = edad
        self.calificaciones = calificaciones

    def calcular_promedio(self):
        if not self.calificaciones:
            return 0
        return sum(self.calificaciones) / len(self.calificaciones)


est = Estudiante("Ana", 20, [4.5, 3.8, 5.0])
print(f"Promedio de {est.nombre}: {est.calcular_promedio():.2f}")