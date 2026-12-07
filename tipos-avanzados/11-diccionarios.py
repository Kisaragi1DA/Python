# Creacción del diccionario {key: valor, key2: valor2}
punto = {"x": 25, "y": 32}
# print(punto)
# Al tratarse de un diccionario el cual tiene valores yo puedo traer estos llamandolos al como un id / Ojo no funciona como un indice
print(punto["x"])
print(punto["y"])

punto["z"] = 45  # Agregar item a nuestro diccionario
print(punto)

# print(punto, punto["p"]) # // Al no existir "p" mi terminal marca error
if "p" in punto:
    # Al no existir "p" no se cumple la condición para mostrar el mensaje en la terminal
    print("Cordenada encontrada", punto["p"])

# // metodo de busqueda en diccionario con .get //

print(punto.get("x"))
# A diferencia de los metodos pasados que marcan error este me arroja un None para indicar que no existe
print(punto.get("p"))
# print(punto.get("p", 97)) # // Aunque yo podria agregar un valor por defecto despues de la , por si el valor no existe

# // Eliminar - metodos //

del punto["x"]
del (punto["y"])

# //

print(punto)
punto["x"] = 80

for valor in punto:
    # si solo dejara valor me trairia unicamente las keys sin sus respectivos valores
    print(valor, punto[valor])

for valor in punto.items():  # con la palabra items me devuelve mi key junto a su valor y a modo de tuplas
    print(valor)

for llave, valor in punto.items():  # Desempaquetado de tuplas
    print(llave, valor)


usuarios = [
    {"id": 1, "nombre": "Beacko"},
    {"id": 2, "nombre": "Puck"},
    {"id": 3, "nombre": "Shala"},
    {"id": 4, "nombre": "Shiru"},
]

for usuario in usuarios:
    print(usuario["nombre"])
