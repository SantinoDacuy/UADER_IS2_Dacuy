#*------------------------------------------------------------------------
#* Ejercicio 4: Factory para facturación
#*------------------------------------------------------------------------

class Factura:
    def __init__(self, importe):
        self.importe = importe

    def mostrar(self):
        pass

class IVAResponsable(Factura):
    def mostrar(self):
        print(f"Factura A - Total: ${self.importe:.2f}")

class IVANoInscripto(Factura):
    def mostrar(self):
        print(f"Factura C - Total: ${self.importe:.2f}")

class IVAExento(Factura):
    def mostrar(self):
        print(f"Factura E - Total: ${self.importe:.2f}")

class FacturaFactory:
    @staticmethod
    def crear_factura(tipo, importe):
        if tipo == "responsable":
            return IVAResponsable(importe)
        elif tipo == "noinscripto":
            return IVANoInscripto(importe)
        elif tipo == "exento":
            return IVAExento(importe)
        else:
            raise ValueError("Condición impositiva desconocida")

# Ejemplo de uso
factura = FacturaFactory.crear_factura("responsable", 1500)
factura.mostrar()
