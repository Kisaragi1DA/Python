class Perro:

    Patas = 4

    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    @classmethod  # Convertir a metodo de clase / con cls hacemos referencia a la clase en vez de la instancia como es el caso de self
    def hablar(cls):
        print(" Woof")

    @classmethod  # En este metodo usamos un Factory Method para crear una instacia a traves de un metodo de clase
    def factory(cls):
        return cls("Puck", 400)


Perro.hablar()
mi_perro = Perro("Ronnie", 2)
mi_perro2 = Perro("Shepard", 4)
print(mi_perro.edad, mi_perro.nombre)
mi_perro3 = Perro.factory()
print(mi_perro3.nombre, mi_perro3.edad)
