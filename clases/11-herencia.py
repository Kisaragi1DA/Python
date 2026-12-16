class Animal:
    def comer(self):
        print("Comiendo")


class Perro(Animal):
    # Al colocar la clase Animal entre mis () le estoy indicando a mi clase que va a heredar los metodos contenidos de la clase mencionada.
    # Esto se conoce como herencia y podre llamar desde mi clase perro a los metodos de comer y pasear.
    def pasear(self):
        print("Paseando")


class Gato(Perro):
    # Si vuevlo a colocar una clase que haya heredado metodos de una pasada se heredan metodos de esa clase y de la anterior.
    # Esto es herencia multi-nivel y solo es recomendado hacerlo en un maximo de 2 niveles.
    def jugar(self):
        print("Jugando")


# // Herencia //
# mascota = Perro()
# mascota.comer()
# mascota.pasear()

# // Herencia Multi-nivel
mascota = Gato()
mascota.pasear()
mascota.comer()
mascota.jugar()
