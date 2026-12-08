# self hace referencia a una instancia (Es una variable la cual puede ir cambiando)

class Perro:
    # def __init__ (self): Indicamos la creación de un constructor
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def hablar(self):
        print(f"{self.nombre} dice: Woof")


mi_perro = Perro("Ronnie", 2)  # Instancia 1
mi_perro2 = Perro("Shepard", 4)  # Instancia 2

print(mi_perro.nombre)
print(mi_perro.edad)
mi_perro.hablar()
mi_perro2.hablar()
