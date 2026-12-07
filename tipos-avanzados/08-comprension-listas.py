usuarios = [
    ["Coraline", 2],
    ["Ainz", 7],
    ["Saber", 3]
]

# nombres = []
# for usuario in usuarios:
#     nombres.append(usuario[0]) # Esta es una manera de realizar la transformación de un listado con lo modificadores que hemos visto
# print(nombres)

# // Manera de hacerlo con una sola linea //

# nombres = [expresion for item in items] # expresión de referencia

# nombres = [usuario[0] for usuario in usuarios] # Transformación (map)
# nombres = [usuario for usuario in usuarios if usuario[1] > 2]  # Filtración (filter)

# Transformación y filtro de una lista
# nombres = [usuario[0] for usuario in usuarios if usuario[1] > 2]

# print(nombres)

# // Misma operacion con funciones map y filter (uso de lambda) //

nombres = list(map(lambda usuario: usuario[0], usuarios))
nombres2 = list(filter(lambda usuario: usuario[1] > 2, usuarios))

print(nombres)
print(nombres2)
