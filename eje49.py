class Neurona:
    def __init__(self, peso):
        self.peso = peso

class Red:
    def __init__(self):
        self.neuronas = []

class Entrenamiento:
    def __init__(self, red):
        self.red = red

class Prediccion:
    def __init__(self, red, entrada):
        self.red = red
        self.entrada = entrada
 
n1 = Neurona(0.5)
red = Red()
red.neuronas.append(n1)
pred = Prediccion(red, [1,2,3])
print("Predicción realizada con red de", len(red.neuronas), "neuronas")
