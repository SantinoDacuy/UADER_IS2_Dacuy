#*------------------------------------------------------------------------
#* Ingeniería de Software II
#* Trabajo Práctico 3 — Patrones de Creación
#* Ejercicio 1: Singleton para cálculo de factorial
#*------------------------------------------------------------------------

class Factorial:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Factorial, cls).__new__(cls)
        return cls._instance

    def calcular(self, n):
        if n == 0 or n == 1:
            return 1
        else:
            return n * self.calcular(n-1)

# Ejemplo de uso
f1 = Factorial()
f2 = Factorial()

print(f1 is f2)  # Debe ser True

print(f"5! = {f1.calcular(5)}")
