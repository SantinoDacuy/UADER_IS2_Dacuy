#*------------------------------------------------------------------------
#* Ejercicio 2: Singleton para cálculo de impuestos
#*------------------------------------------------------------------------

class CalculadoraImpuestos:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(CalculadoraImpuestos, cls).__new__(cls)
        return cls._instance

    def calcular_total(self, base_imponible):
        iva = base_imponible * 0.21
        iibb = base_imponible * 0.05
        contribuciones = base_imponible * 0.012
        return base_imponible + iva + iibb + contribuciones

# Ejemplo de uso
calc1 = CalculadoraImpuestos()
calc2 = CalculadoraImpuestos()

print(calc1 is calc2)  # Debe ser True

importe_total = calc1.calcular_total(1000)
print(f"Importe total con impuestos: ${importe_total:.2f}")
