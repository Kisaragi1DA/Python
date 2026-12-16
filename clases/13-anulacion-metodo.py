class Ave:  # Clase padre

    def __init__(self):
        self.volador = "True"

    def vuela(self):
        print("Ave volando")


class Pato(Ave):  # Subclase

    def __init__(self):
        self.nadador = "True"
        super().__init__()
# La palabra super() me deja ejecutar todos los metodos que se encuentren en mi clase padre sin que se interpongan con los de mi subclase

    def vuela(self):
        print("Pato volando")
        super().vuela()


animal = Pato()
animal.vuela()
print(animal.nadador, animal.volador)
