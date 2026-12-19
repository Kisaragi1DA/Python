class Productos:

    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def __str__(self):
        return f"Producto: {self.nombre} - Precio: {self.precio}"


class Caja_Registradora:

    def __init__(self, productos):
        self.productos = productos

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def obtener_total(self):
        suma = 0
        for producto in self.productos:
            suma += producto.precio
        return suma

    def listar_productos(self):
        for producto in self.productos:
            print(producto)

    def dar_cambio(self, pago):
        total = self.obtener_total()
        if pago < total:
            return ("El pago es insuficiente")
        self.productos = []
        return pago - total


manzana = Productos("Manzana", 0.5)

pan = Productos("Pan", 1)

caja = Caja_Registradora([manzana])
caja.agregar_producto(pan)
print(f"El total es: {caja.obtener_total()}")
caja.listar_productos()
print(f"Cambio: {caja.dar_cambio(2)}")
