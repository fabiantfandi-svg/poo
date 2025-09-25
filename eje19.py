class ElementoSistema:
    def __init__(self, nombre):
        self.nombre = nombre

    def mostrar(self, nivel=0):
        pass

class Archivo(ElementoSistema):
    def mostrar(self, nivel=0):
        print("  " * nivel + f"Archivo: {self.nombre}")

class Carpeta(ElementoSistema):
    def __init__(self, nombre):
        super().__init__(nombre)
        self.elementos = []

    def agregar(self, elemento):
        self.elementos.append(elemento)

    def mostrar(self, nivel=0):
        print("  " * nivel + f"Carpeta: {self.nombre}")
        for e in self.elementos:
            e.mostrar(nivel+1)

root = Carpeta("Root")
root.agregar(Archivo("documento.txt"))
sub = Carpeta("Imagenes")
sub.agregar(Archivo("foto1.png"))
sub.agregar(Archivo("foto2.jpg"))
root.agregar(sub)
root.mostrar()
