class Caminador:
    def caminar(self):
        print("Caminando")


class Nadador:
    def nadar(self):
        print("Nadando")


class Volador:
    def volar(self):
        print("Volando")


class Pato(Volador, Nadador, Caminador):
    # Si yo quisiera que solo una clase heredara multiples metodos y no aplicar la multi nivel, puedo separar con , para heredar diversas clases
    def fluffy(self):
        print("Esponjoso")


# // Herencia multiple //
mascota = Pato()
mascota.fluffy()
mascota.caminar()
mascota.nadar()
mascota.volar()
