# Las tuplas no pueden ser modificadas

numeros = (1, 2, 3) + (3, 4, 5)
print(numeros)

# Función para transformar un listado en tuplas / La función tuple puede recibir cualquier elemento que pueda ser iterable
punto = tuple([1, 2])
print(punto)
# punto.pop() # La siguiente expresión no me deja ejecutarla ya que no puedo modificar la tupla

# Puedo realizarlo ya que me crea un nuevo listado sin modificar el original
sinNumeros = numeros[:2]
print(sinNumeros)
primero, segundo, *otros = numeros
print(primero, otros)
for n in numeros:
    print(n)

# Forma de modificar una tupla

listaNumeros = list(numeros)
listaNumeros.pop(2)
print(listaNumeros)
