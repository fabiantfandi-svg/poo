class ContadorTexto:
    def __init__(self, texto):
        self.texto = texto

    def contar_palabras(self):
        return len(self.texto.split())

    def contar_caracteres(self):
        return len(self.texto)

    def contar_lineas(self):
        return len(self.texto.splitlines())


texto = """Hola mundo
Esto es una prueba.
¡Funciona!"""

contador = ContadorTexto(texto)
print(f"Palabras: {contador.contar_palabras()}")
print(f"Caracteres: {contador.contar_caracteres()}")
print(f"Líneas: {contador.contar_lineas()}")