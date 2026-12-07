# Importamos un modulo de collections y usamos la calse deque

# La clase deque (double-ended queue) del módulo collections sirve para tener una estructura de datos parecida a una lista, pero optimizada para insertar y eliminar elementos tanto al principio como al final.

from collections import deque

lista = deque([1, 2])

lista.append(3)
lista.popleft()

print(lista)
if not lista:
    print("Lista vacia")
