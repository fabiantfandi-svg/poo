class Producto:
    def __init__(self, nombre, stock):
        self.nombre = nombre
        self.stock = stock

class Proveedor:
    def __init__(self, nombre):
        self.nombre = nombre

class Orden:
    def __init__(self, producto, cantidad):
        self.producto = producto
        self.cantidad = cantidad

class Almacen:
    def __init__(self):
        self.productos = []
 
p = Producto("Laptop", 20)
prov = Proveedor("TechPro")
o = Orden(p, 10)
alm = Almacen()
alm.productos.append(p)
print(f"Orden de {o.cantidad} {p.nombre} al proveedor {prov.nombre}")
