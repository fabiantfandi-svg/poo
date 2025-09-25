class Contacto:
    def __init__(self, nombre, telefono, email):
        self.nombre = nombre
        self.telefono = telefono
        self.email = email

    def __str__(self):
        return f"{self.nombre} - Tel: {self.telefono}, Email: {self.email}"

class Agenda:
    def __init__(self):
        self.contactos = []

    def agregar_contacto(self, contacto):
        self.contactos.append(contacto)

    def buscar_por_nombre(self, nombre):
        resultados = [c for c in self.contactos if nombre.lower() in c.nombre.lower()]
        return resultados


agenda = Agenda()
agenda.agregar_contacto(Contacto("Ana", "123456", "ana@email.com"))
agenda.agregar_contacto(Contacto("Luis", "654321", "luis@email.com"))

busqueda = agenda.buscar_por_nombre("ana")
for contacto in busqueda:
    print(contacto)