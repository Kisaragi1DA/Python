class Perro:

    def __init__(self, nombre):
        self.nombre = nombre

    @property  # El decorador property solo se usa con funciones que nos retornar un valor como los getter
    def nombre(self):
        print("pasando por property")
        return self.__nombre

    @nombre.setter  # El decorador property me crea un nuevo decorador el cual mando a llamar con el nombre de mi metodo y le indico cual sera el setter
    def nombre(self, nombre):
        print("pasando por setter")
        if nombre.strip():
            self.__nombre = nombre
        return


perro = Perro("Lucas")
print(perro.nombre)
