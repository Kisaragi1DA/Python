class MiError(Exception):  # Creamos mi clase error y la definimos para todas las excepciones (Puede ser para una excepcion en especifico)
    def __init__(self, mensaje, codigo):
        self.mensaje = mensaje
        self.codigo = codigo

    def __str__(self):
        return f"{self.mensaje} - Codigo: {self.codigo}"


def division(n=0):
    if n == 0:
        # Invocamos mi error con sus respectivos atributos
        raise MiError("Error, no se puede dividir entre 0", 805)
    return 5 / n


try:
    division()
except MiError as e:
    print(e)
