from abc import ABC, abstractmethod


class Vehiculo(ABC):

    @property
    @abstractmethod
    def marca(self):
        pass

    @property
    @abstractmethod
    def modelo(self):
        pass

    @abstractmethod
    def descripción(self):
        pass


class Coche(Vehiculo):
    marca = "Nissan"
    modelo = "Versa"

    def descripción(self):
        print(f"Coche - Marca: {self.marca} - Modelo: {self.modelo}")


class Moto(Vehiculo):
    marca = "Yamaha"
    modelo = "MT-07"

    def descripción(self):
        print(f"Moto - Marca: {self.marca} - Modelo: {self.modelo}")


class Bicicleta(Vehiculo):
    marca = "Giant"
    modelo = "Escape 3"

    def descripción(self):
        print(f"Bicicleta - Marca: {self.marca} - Modelo: {self.modelo}")


coche = Coche()
moto = Moto()
bicicleta = Bicicleta()

coche.descripción()
moto.descripción()
bicicleta.descripción()
