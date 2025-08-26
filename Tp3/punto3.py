#*------------------------------------------------------------------------
#* Ejercicio 3: Factory Method para método de entrega
#*------------------------------------------------------------------------

from abc import ABC, abstractmethod

class Entrega(ABC):
    @abstractmethod
    def entregar(self):
        pass

class Mostrador(Entrega):
    def entregar(self):
        print("Entrega en mostrador.")

class RetiroCliente(Entrega):
    def entregar(self):
        print("Retirado por el cliente.")

class Delivery(Entrega):
    def entregar(self):
        print("Enviado por delivery.")

class HamburguesaFactory:
    @staticmethod
    def crear_entrega(tipo):
        if tipo == "mostrador":
            return Mostrador()
        elif tipo == "retiro":
            return RetiroCliente()
        elif tipo == "delivery":
            return Delivery()
        else:
            raise ValueError("Método de entrega desconocido")

# Ejemplo de uso
entrega = HamburguesaFactory.crear_entrega("delivery")
entrega.entregar()
