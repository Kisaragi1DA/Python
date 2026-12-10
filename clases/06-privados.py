class Perro:

    Patas = 4

    def __init__(self, nombre, edad):
        # Las propiedades privadas las usamos para indicar que un valor no debe ser modificado
        self.__nombre = nombre
        self.edad = edad

    def hablar(self):
        print(f" {self.__nombre} Woof")

    def get_nombre(self):
        return self.__nombre

    def set_nombre(self, nombre):
        self.__nombre = nombre

    @classmethod
    def factory(cls):
        return cls("Puck", 400)


perro1 = Perro.factory()
perro1.hablar()
# print(perro1.__nombre) // No me deja acceder al nombre ya que es una propiedad privada de la clase
# Podemos acceder a la propiedad privada a traves de un metodo
print(perro1.get_nombre())
perro1.set_nombre("Lucas")  # De igual manera modificarlo
print(perro1.get_nombre())
