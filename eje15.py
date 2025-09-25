import time

class Semaforo:
    def __init__(self):
        self.estados = [("Rojo", 5), ("Verde", 4), ("Amarillo", 2)]
        self.indice = 0

    def cambiar(self):
        estado, duracion = self.estados[self.indice]
        print(f"Semáforo en {estado} ({duracion}s)")
        time.sleep(1)
        self.indice = (self.indice + 1) % len(self.estados)


semaforo = Semaforo()
for _ in range(6):
    semaforo.cambiar()
