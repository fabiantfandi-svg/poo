class ProductoCarrito:
    def __init__(self, nombre, precio, cantidad=1):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

class CarritoCompras:
    def __init__(self):
        self.productos = []

    def agregar(self, producto):
        self.productos.append(producto)

    def calcular_total(self, descuento=0):
        total = sum(p.precio * p.cantidad for p in self.productos)
        return total * (1 - descuento)

carrito = CarritoCompras()
carrito.agregar(ProductoCarrito("Camisa", 50, 2))
carrito.agregar(ProductoCarrito("Zapatos", 80, 1))
print("Total con 10% descuento:", carrito.calcular_total(0.1))
