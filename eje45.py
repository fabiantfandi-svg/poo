class Paciente:
    def __init__(self, nombre):
        self.nombre = nombre

class Doctor:
    def __init__(self, nombre):
        self.nombre = nombre

class Departamento:
    def __init__(self, nombre):
        self.nombre = nombre

class Tratamiento:
    def __init__(self, paciente, doctor, descripcion):
        self.paciente = paciente
        self.doctor = doctor
        self.descripcion = descripcion
 
p = Paciente("Ana")
d = Doctor("Dr. Pérez")
t = Tratamiento(p, d, "Terapia física")
print(f"{p.nombre} recibe {t.descripcion} con {d.nombre}")
