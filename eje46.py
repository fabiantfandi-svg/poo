class Freelancer:
    def __init__(self, nombre):
        self.nombre = nombre

class Cliente:
    def __init__(self, nombre):
        self.nombre = nombre

class Proyecto:
    def __init__(self, descripcion):
        self.descripcion = descripcion

class Propuesta:
    def __init__(self, freelancer, proyecto, precio):
        self.freelancer = freelancer
        self.proyecto = proyecto
        self.precio = precio

f = Freelancer("Luis")
c = Cliente("EmpresaX")
p = Proyecto("Página web")
prop = Propuesta(f, p, 1000)
print(f"{f.nombre} ofertó {prop.precio} para {p.descripcion}")
