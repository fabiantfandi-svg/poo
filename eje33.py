class Cliente:
    def __init__(self, nombre):
        self.nombre = nombre

class Pedido:
    def __init__(self, cliente):
        self.cliente = cliente
        self.detalles = []
        self.estado = "Pendiente"

    def agregar_detalle(self, producto, cantidad):
        self.detalles.append(DetallePedido(producto, cantidad))

class DetallePedido:
    def __init__(self, producto, cantidad):
        self.producto = producto
        self.cantidad = cantidad

c = Cliente("Pedro")
p = Pedido(c)
p.agregar_detalle("Pizza", 2)
p.agregar_detalle("Refresco", 3)
print(f"Pedido de {c.nombre}: {[(d.producto, d.cantidad) for d in p.detalles]}")
