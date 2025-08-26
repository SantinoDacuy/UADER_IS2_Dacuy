#*------------------------------------------------------------------------
#* Ejercicio 6: Prototype recursivo
#*------------------------------------------------------------------------

import copy

class Prototipo:
    def __init__(self, valor):
        self.valor = valor

    def clonar(self):
        return copy.deepcopy(self)

# Ejemplo de uso
obj1 = Prototipo(10)
obj2 = obj1.clonar()
obj3 = obj2.clonar()

print(f"obj1 valor: {obj1.valor}")
print(f"obj2 valor: {obj2.valor}")
print(f"obj3 valor: {obj3.valor}")
