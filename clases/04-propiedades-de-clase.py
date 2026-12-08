class Perro:

    Patas = 4  # Propiedad de mi clase

    def __init__(self, nombre, edad):
        self.nombre = nombre  # Propiedades de mi instancia
        self.edad = edad

    def hablar(self):
        print(f"{self.nombre} dice: Woof")


mi_perro = Perro("Ronnie", 2)  # Instancia 1
mi_perro2 = Perro("Shepard", 4)  # Instancia 2

print(Perro.Patas)
Perro.Patas = 2  # Cambio de la propiedad de mi clase de manera general
print(mi_perro.Patas)
mi_perro2.Patas = 3  # Cambio de la propiedad unicamente a esta instancia
print(mi_perro2.Patas)
