class Perro:
    def hablar(self):  # Nota: Cuando una función esta dentro de una clase se le llama metodo
        print("Woof")


mi_perro = Perro()
print(type(mi_perro))  # Conocer el origen de mi clase

mi_perro.hablar()  # Llamar al metodo dentro de mi clase

# isinstance(Objeto, Clase) // Corroboreamos con boolean si es verdad o falso
print(isinstance(mi_perro, Perro))
