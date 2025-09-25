class Instrumento:
    def tocar(self):
        pass

class Guitarra(Instrumento):
    def tocar(self):
        return "Tocando la guitarra 🎸"

class Piano(Instrumento):
    def tocar(self):
        return "Tocando el piano 🎹"

class Bateria(Instrumento):
    def tocar(self):
        return "Tocando la batería 🥁"


insts = [Guitarra(), Piano(), Bateria()]
for i in insts:
    print(i.tocar())
