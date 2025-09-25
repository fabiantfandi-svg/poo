from datetime import date, timedelta

class Libro:
    def __init__(self, titulo):
        self.titulo = titulo
        self.disponible = True

class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre

class Prestamo:
    def __init__(self, libro, usuario, dias=7):
        self.libro = libro
        self.usuario = usuario
        self.fecha_vencimiento = date.today() + timedelta(days=dias)
        libro.disponible = False

    def multa(self):
        retraso = (date.today() - self.fecha_vencimiento).days
        return max(0, retraso * 2)

libro = Libro("Cien años de soledad")
usuario = Usuario("Juan")
prestamo = Prestamo(libro, usuario, 3)
print("Multa:", prestamo.multa())
