class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre

class Contenido:
    def __init__(self, titulo, genero):
        self.titulo = titulo
        self.genero = genero

class Playlist:
    def __init__(self, nombre):
        self.nombre = nombre
        self.contenidos = []

class Suscripcion:
    def __init__(self, usuario, plan):
        self.usuario = usuario
        self.plan = plan
 
u = Usuario("Carlos")
c = Contenido("Inception", "Sci-Fi")
pl = Playlist("Favoritos")
pl.contenidos.append(c)
s = Suscripcion(u, "Premium")
print(f"{u.nombre} tiene plan {s.plan} y playlist {pl.nombre}")
