class MiError(Exception):
    def __init__(self, mensaje):
        self.mensaje = mensaje

    def __str__(self):
        return f"Lo sentimos - {self.mensaje}"


class CajaRegistradora:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, nombre, precio):
        self.productos.append({"Nombre": nombre, "Precio": precio})

    def obtener_total(self):
        suma = 0
        for producto in self.productos:
            suma += producto["Precio"]
        return suma

    def dar_cambio(self, pago):
        total = self.obtener_total()
        if pago < total:
            raise MiError("El pago es insuficiente")
        self.productos = []
        return pago - total


caja = CajaRegistradora()
caja.agregar_producto("Manzana", 0.5)
caja.agregar_producto("Pan", 1)
print(f"Total: {caja.obtener_total()}")
# print(f"Cambio: {caja.dar_cambio(2)}")
try:
    print(f"Cambio: {caja.dar_cambio(1)}")
except MiError as e:
    print(e)
