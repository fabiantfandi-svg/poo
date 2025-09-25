class Estudiante:
    def __init__(self, nombre):
        self.nombre = nombre

class Profesor:
    def __init__(self, nombre, instrumento):
        self.nombre = nombre
        self.instrumento = instrumento

class Clase:
    def __init__(self, estudiante, profesor, horario):
        self.estudiante = estudiante
        self.profesor = profesor
        self.horario = horario


e = Estudiante("Lucía")
p = Profesor("Carlos", "Piano")
c = Clase(e, p, "Lunes 10am")
print(f"{e.nombre} tiene clase de {p.instrumento} con {p.nombre} el {c.horario}")
