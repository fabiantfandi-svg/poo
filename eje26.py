class Materia:
    def __init__(self, nombre, creditos):
        self.nombre = nombre
        self.creditos = creditos

class Calificacion:
    def __init__(self, materia, nota):
        self.materia = materia
        self.nota = nota

class Estudiante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.calificaciones = []

    def agregar_calificacion(self, materia, nota):
        self.calificaciones.append(Calificacion(materia, nota))

    def promedio(self):
        total = sum(c.nota * c.materia.creditos for c in self.calificaciones)
        creditos = sum(c.materia.creditos for c in self.calificaciones)
        return total / creditos

mate = Materia("Matemáticas", 3)
prog = Materia("Programación", 4)
e = Estudiante("Carlos")
e.agregar_calificacion(mate, 4.5)
e.agregar_calificacion(prog, 5)
print("Promedio:", e.promedio())
