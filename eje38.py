class Curso:
    def __init__(self, nombre):
        self.nombre = nombre
        self.modulos = []

class Modulo:
    def __init__(self, titulo):
        self.titulo = titulo
        self.lecciones = []

class Leccion:
    def __init__(self, titulo):
        self.titulo = titulo

class Estudiante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.cursos = []


c = Curso("Python Básico")
m = Modulo("Introducción")
m.lecciones.append(Leccion("Variables"))
c.modulos.append(m)
e = Estudiante("Pedro")
e.cursos.append(c)
print(f"{e.nombre} inscrito en {c.nombre} con módulo {m.titulo}")
