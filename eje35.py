class Candidato:
    def __init__(self, nombre):
        self.nombre = nombre
        self.votos = 0

    def votar(self):
        self.votos += 1

class Votante:
    def __init__(self, nombre):
        self.nombre = nombre

class Eleccion:
    def __init__(self):
        self.candidatos = []

    def agregar_candidato(self, candidato):
        self.candidatos.append(candidato)

    def resultados(self):
        return {c.nombre: c.votos for c in self.candidatos}

 
c1, c2 = Candidato("Ana"), Candidato("Luis")
eleccion = Eleccion()
eleccion.agregar_candidato(c1)
eleccion.agregar_candidato(c2)
c1.votar(); c2.votar(); c1.votar()
print("Resultados:", eleccion.resultados())
