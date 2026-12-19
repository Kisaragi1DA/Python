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
        return [str(producto) for producto in self.productos]

    def dar_cambio(self, pago):
        total = self.obtener_total()
        if pago < total:
            return ("El pago es insuficiente")
        self.productos = []
        return pago - total


class Cuentas:

    def __init__(self):
        self.cuentas = []

    def agregar_cuenta(self, caja_registradora):
        lista_productos = caja_registradora.listar_productos()
        total = caja_registradora.obtener_total()
        self.cuentas.append({'productos': lista_productos, 'total': total})

    def obtener_total_cuentas(self):
        return sum(cuenta['total'] for cuenta in self.cuentas)

    def obtener_ticket_promedio(self):
        if not self.cuentas:
            return 0
        return self.obtener_total_cuentas() / len(self.cuentas)

    def listar_cuentas(self):
        return self.cuentas


manzana = Productos("Manzana", 0.5)
pan = Productos("Pan", 1)

caja = Caja_Registradora([manzana, pan])
registro_cuentas = Cuentas()

print("Total:", caja.obtener_total())
print(caja.listar_productos())

print("Total:", caja.obtener_total())
registro_cuentas.agregar_cuenta(caja)
print("Cambio:", caja.dar_cambio(2.0))
print(caja.listar_productos())

leche = Productos("Leche", 1.5)

caja.agregar_producto(leche)
print("Total:", caja.obtener_total())
registro_cuentas.agregar_cuenta(caja)
print("Cambio:", caja.dar_cambio(3.0))
print(caja.listar_productos())

huevos = Productos("Huevos", 2)
queso = Productos("Queso", 3)
jamon = Productos("Jamon", 4)
pan2 = Productos("Pan", 1)

caja.agregar_producto(huevos)
caja.agregar_producto(queso)
caja.agregar_producto(jamon)
caja.agregar_producto(pan2)
print("Total:", caja.obtener_total())
registro_cuentas.agregar_cuenta(caja)
print("Cambio:", caja.dar_cambio(10.0))

ticket_promedio_dia = registro_cuentas.obtener_ticket_promedio()
corte_dia = registro_cuentas.obtener_total_cuentas()
cuentas = registro_cuentas.listar_cuentas()

print("Cuentas del día:", cuentas)
print(f"El ticket promedio del día es de: {ticket_promedio_dia}")
print(f"El total de ventas del día es de: {corte_dia}")
