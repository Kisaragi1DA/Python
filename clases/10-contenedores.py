class Productos:

    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def __str__(self):  # Con este metodo al construir mi producto traemos su información
        return f"Producto: {self.nombre} - Precio: {self.precio}"


class Categorias:

    productos = []  # Creamos un listado vacio para almacenar mis productos

    def __init__(self, nombre, productos):
        self.nombre = nombre
        self.productos = productos

    def agregar(self, producto):  # Metodo para agregar productos que no estuvieran en el listado inicial
        self.productos.append(producto)

    def imprimir(self):  # Iteramos mi listado para visualizar cada producto
        for producto in self.productos:
            print(producto)


Mouse = Productos("Mouse Razer", 1250)
Teclado = Productos("Teclado Machenike", 590)
Monitor = Productos(" Monitor Samsung", 3200)

Tecnologia = Categorias("Tecnologia", [Mouse, Teclado])
Tecnologia.agregar(Monitor)

Tecnologia.imprimir()
