class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre

class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

class Carrito:
    def __init__(self, usuario):
        self.usuario = usuario
        self.productos = []

    def agregar(self, producto):
        self.productos.append(producto)

class Orden:
    def __init__(self, carrito):
        self.usuario = carrito.usuario
        self.total = sum(p.precio for p in carrito.productos)

class Pago:
    def __init__(self, metodo, monto):
        self.metodo = metodo
        self.monto = monto
 
u = Usuario("Laura")
carrito = Carrito(u)
carrito.agregar(Producto("Libro", 30))
carrito.agregar(Producto("Camisa", 50))
orden = Orden(carrito)
pago = Pago("Tarjeta", orden.total)
print(f"Usuario {u.nombre} pagó {pago.monto} con {pago.metodo}")
