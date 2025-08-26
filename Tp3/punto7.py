#*------------------------------------------------------------------------
#* Ejercicio 7: Abstract Factory — Sistema de Hotel
#*------------------------------------------------------------------------

from abc import ABC, abstractmethod

# Abstract Factory
class HotelFactory(ABC):
    @abstractmethod
    def crear_habitacion(self):
        pass

    @abstractmethod
    def crear_servicio(self):
        pass

# Productos Abstractos
class Habitacion(ABC):
    @abstractmethod
    def descripcion(self):
        pass

class Servicio(ABC):
    @abstractmethod
    def descripcion(self):
        pass

# Productos Concretos
class Habitacion3Estrellas(Habitacion):
    def descripcion(self):
        return "Habitación estándar con ventilador."

class Servicio3Estrellas(Servicio):
    def descripcion(self):
        return "Desayuno continental."

class Habitacion5Estrellas(Habitacion):
    def descripcion(self):
        return "Suite de lujo con jacuzzi."

class Servicio5Estrellas(Servicio):
    def descripcion(self):
        return "Desayuno buffet + spa."

# Factories Concretas
class Hotel3EstrellasFactory(HotelFactory):
    def crear_habitacion(self):
        return Habitacion3Estrellas()

    def crear_servicio(self):
        return Servicio3Estrellas()

class Hotel5EstrellasFactory(HotelFactory):
    def crear_habitacion(self):
        return Habitacion5Estrellas()

    def crear_servicio(self):
        return Servicio5Estrellas()

# Cliente
def cliente(factory: HotelFactory):
    habitacion = factory.crear_habitacion()
    servicio = factory.crear_servicio()

    print(habitacion.descripcion())
    print(servicio.descripcion())

# Ejemplo de uso
print("Reserva en Hotel 3 Estrellas:")
cliente(Hotel3EstrellasFactory())

print("\nReserva en Hotel 5 Estrellas:")
cliente(Hotel5EstrellasFactory())
