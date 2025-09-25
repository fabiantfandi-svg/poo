class Empleado:
    def __init__(self, nombre):
        self.nombre = nombre

    def calcular_salario(self):
        raise NotImplementedError

class EmpleadoTiempoCompleto(Empleado):
    def __init__(self, nombre, salario_mensual):
        super().__init__(nombre)
        self.salario_mensual = salario_mensual

    def calcular_salario(self):
        return self.salario_mensual

class EmpleadoMedioTiempo(Empleado):
    def __init__(self, nombre, horas, tarifa):
        super().__init__(nombre)
        self.horas = horas
        self.tarifa = tarifa

    def calcular_salario(self):
        return self.horas * self.tarifa


e1 = EmpleadoTiempoCompleto("Ana", 3000)
e2 = EmpleadoMedioTiempo("Luis", 80, 15)

for e in [e1, e2]:
    print(f"{e.nombre} gana {e.calcular_salario()}")
