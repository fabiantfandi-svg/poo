class Categoria:
    def __init__(self, nombre):
        self.nombre = nombre

class Producto:
    def __init__(self, nombre, stock, categoria):
        self.nombre = nombre
        self.stock = stock
        self.categoria = categoria

class Inventario:
    def __init__(self):
        self.productos = []

    def agregar(self, producto):
        self.productos.append(producto)

    def buscar(self, nombre):
        return [p for p in self.productos if nombre.lower() in p.nombre.lower()]

inv = Inventario()
inv.agregar(Producto("Laptop", 10, Categoria("Electrónica")))
inv.agregar(Producto("Mouse", 30, Categoria("Accesorios")))
print("Buscar:", [p.nombre for p in inv.buscar("lap")])
