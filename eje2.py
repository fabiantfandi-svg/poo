class Calculadora:
    def sumar(self, a, b):
        return a + b

    def restar(self, a, b):
        return a - b

    def multiplicar(self, a, b):
        return a * b

    def dividir(self, a, b):
        if b == 0:
            return "Error: división por cero"
        return a / b

a = 7
b = 4

print(f"Suma: {Calculadora().sumar(a, b)}")
print(f"Resta: {Calculadora().restar(a, b)}")
print(f"Multiplicación: {Calculadora().multiplicar(a, b)}")
print(f"División: {Calculadora().dividir(a, b)}")