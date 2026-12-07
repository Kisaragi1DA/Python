lista1 = [1, 2, 3, 4, 5]
print(*lista1)  # Forma de desempaquetar una lista con el operador *

lista2 = [6, 7, 8]
combinado = [*lista1, *lista2]
print(combinado)  # Desempaqueto dos listas para proceder a combinarlas en una sola

# // Desempaquetar diccionarios //

punto1 = {"x": 23}
punto2 = {"y": 32}

# Utilizamos el operador ** en el caso de diccionarios y de igual manera podemos agregar parametros si quisieramos
nuevoPunto = {**punto1, **punto2}
print(nuevoPunto)
