class Grupo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.miembros = []

class Evento:
    def __init__(self, nombre, fecha):
        self.nombre = nombre
        self.fecha = fecha

class Mensaje:
    def __init__(self, texto, autor):
        self.texto = texto
        self.autor = autor

class Notificacion:
    def __init__(self, texto):
        self.texto = texto
 
g = Grupo("Programadores")
g.miembros.append("Juan")
evento = Evento("Hackathon", "2025-12-01")
msg = Mensaje("Hola equipo!", "Juan")
notif = Notificacion("Tienes un nuevo mensaje")
print(f"Grupo: {g.nombre}, Evento: {evento.nombre}, Mensaje: {msg.texto}")
