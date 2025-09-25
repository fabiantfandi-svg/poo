class Producto:
    def __init__(self, codigo, nombre, precio, stock):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def aplicar_descuento(self, porcentaje):
        """Aplica un descuento al precio del producto."""
        if 0 <= porcentaje <= 100:
            descuento = self.precio * (porcentaje / 100)
            self.precio -= descuento
        else:
            print("Porcentaje de descuento inválido.")

prod = Producto("A001", "Camiseta", 50000, 10)
print(f"Precio original: {prod.precio}")
prod.aplicar_descuento(20)
print(f"Precio con descuento: {prod.precio}")