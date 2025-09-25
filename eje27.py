class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre
        self.publicaciones = []
        self.seguidores = []

    def publicar(self, texto):
        self.publicaciones.append(Publicacion(self, texto))

    def seguir(self, usuario):
        usuario.seguidores.append(self)

class Publicacion:
    def __init__(self, usuario, texto):
        self.usuario = usuario
        self.texto = texto
        self.likes = 0
        self.comentarios = []

    def dar_like(self):
        self.likes += 1

    def comentar(self, usuario, texto):
        self.comentarios.append(Comentario(usuario, texto))

class Comentario:
    def __init__(self, usuario, texto):
        self.usuario = usuario
        self.texto = texto


u1 = Usuario("Ana")
u2 = Usuario("Luis")
u1.publicar("Hola mundo!")
pub = u1.publicaciones[0]
pub.dar_like()
pub.comentar(u2, "¡Bien!")
print(f"{pub.texto} -> Likes: {pub.likes}, Comentarios: {[c.texto for c in pub.comentarios]}")
