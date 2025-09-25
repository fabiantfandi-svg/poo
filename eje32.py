class Paciente:
    def __init__(self, nombre):
        self.nombre = nombre
        self.historial = []

class Doctor:
    def __init__(self, nombre, especialidad):
        self.nombre = nombre
        self.especialidad = especialidad

class Cita:
    def __init__(self, paciente, doctor, fecha):
        self.paciente = paciente
        self.doctor = doctor
        self.fecha = fecha

 
p = Paciente("Ana")
d = Doctor("Dr. López", "Cardiólogo")
c = Cita(p, d, "2025-10-01")
print(f"{p.nombre} tiene cita con {d.nombre} el {c.fecha}")
