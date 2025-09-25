class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre

    def permisos(self):
        return []

class Administrador(Usuario):
    def permisos(self):
        return ["crear", "editar", "eliminar"]

class Cliente(Usuario):
    def permisos(self):
        return ["comprar", "ver"]

class Moderador(Usuario):
    def permisos(self):
        return ["moderar", "bloquear"]


usuarios = [Administrador("Ana"), Cliente("Luis"), Moderador("Eva")]
for u in usuarios:
    print(f"{u.nombre} -> {u.permisos()}")
