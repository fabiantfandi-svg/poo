class ListaTareas:
    def __init__(self):
        self.tareas = []

    def agregar(self, descripcion):
        self.tareas.append({"descripcion": descripcion, "completada": False})

    def eliminar(self, indice):
        if 0 <= indice < len(self.tareas):
            del self.tareas[indice]
            return True
        return False

    def marcar_completada(self, indice):
        if 0 <= indice < len(self.tareas):
            self.tareas[indice]["completada"] = True
            return True
        return False

    def mostrar_todas(self):
        for i, tarea in enumerate(self.tareas):
            estado = "Completada" if tarea["completada"] else "Pendiente"
            print(f"{i}: {tarea['descripcion']} - {estado}")

mi_lista = ListaTareas()

mi_lista.agregar("Estudiar para el examen")
mi_lista.agregar("Comprar leche")
mi_lista.agregar("Llamar al médico")

print("Tareas actuales:")
mi_lista.mostrar_todas()

mi_lista.marcar_completada(1)

print("\nDespués de marcar la tarea 1 como completada:")
mi_lista.mostrar_todas()

mi_lista.eliminar(0)

print("\nDespués de eliminar la tarea 0:")
mi_lista.mostrar_todas()
