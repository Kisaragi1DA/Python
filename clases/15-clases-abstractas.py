from abc import ABC, abstractmethod

# abc viene de abstract class y abstractmethod puede ser aplicado tanto a propiedades como a metodos.


class Model(ABC):  # Al heredar de ABC hago que esta clase no pueda generar sus propias instancias

    @property  # permite usar un método como si fuera un atributo
    # marca algo como abstracto (las subclases deben definirlo)
    @abstractmethod
    def tabla(self):
        pass

    def guardar(self):
        print(f"Guardando {self.tabla} en BBDD")

    @classmethod
    def buscar_por_id(cls, _id):
        print(f"Buscando por id {_id} en la tabla {cls.tabla}")


class Usuario(Model):
    tabla = "Usuario"


usuario = Usuario()

usuario.guardar()
Usuario.buscar_por_id(23)
