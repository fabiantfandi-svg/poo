class Proyecto:
    def __init__(self, nombre):
        self.nombre = nombre
        self.tareas = []

class Tarea:
    def __init__(self, descripcion, empleado):
        self.descripcion = descripcion
        self.empleado = empleado

class Empleado:
    def __init__(self, nombre):
        self.nombre = nombre

class Equipo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.miembros = []
 
e1 = Empleado("Ana")
p = Proyecto("Sistema Web")
t = Tarea("Diseñar base de datos", e1)
p.tareas.append(t)
print(f"Tarea: {t.descripcion} asignada a {t.empleado.nombre}")
