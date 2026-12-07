numeros = [22, 14, 5, 18, 66, 32]

# numeros.sort(reverse=True) # La palabra sort me ayuda a ordenar un listado y a esta misma le podemos agregar parametros como reverse el cual me ordena de manera contraria el contenido de mi listado
numeros2 = sorted(numeros) # sorted crea un nuevo listado de mi iterable modificandolo pero sin afectar el original y de igual manera se le pueden agregar parametros

print(numeros)
print(numeros2)

usuarios = [
            ["Coraline", 2],
            ["Ainz", 7],
            ["Saber", 3]
        ]

def ordenar(elemento):  # Se definio una función donde traigo mi elemento a traves de mi indice (Al tratarse de tuplas me regresara solo los numeros) para poder ordenarlo de manera numerica 
    return elemento[1]

usuarios.sort(key=ordenar, reverse=True) # Utilizamos el metodo sort pero esta vez le pasamos un parametro con la palabra key el cual define la manera de ordenar mi listado
print(usuarios)

# Lambda o función anonima / lamda  parametros:Valores

usuarios.sort(key=lambda el: el[1])
print(usuarios)

# Con la función anonima lambda nos ahorramos definir la función y nombre de esta para solo pasar el parametro y sus valores que en este caso fue un return