class Perro:

    # Los metodos magicos son aquellos que se ejecutan sin necesidad de llamarlos como es el caso del constructor y mi str
    # Estos se representan con dos __metodo magico__

    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def __del__(self):
        print(f"Perro adoptado, felicidades {self.nombre}")

    def __str__(self):
        return f" Clase perro: {self.nombre}"

    def hablar(self):
        print(f" {self.nombre} dice Woof")


perro = Perro("Lorenzo", 2)
# print(perro)
# perro.hablar()
# texto = str(perro)
# print(texto)

# Metodo destructor
del perro
