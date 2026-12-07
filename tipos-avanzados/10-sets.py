# set significca conjunto o grupo

# A pesar de tener valores repetidos me agrupa mis datos y un set lo represento con {}
primer = {1, 1, 2, 3, 3, 4, 5, 5}
# print(primer)
segundo = [5, 6, 7]
# De un listado [] yo puedo convertirlo a un set {} con la función set(iterable)
segundo = set(segundo)
# print(segundo)

# print(primer | segundo) # // El caracter | me sirve para realizar la union de dos elementos, en este caso sets
# print(primer & segundo) # // El caracter & me sirve de intersección, así que solo me devuelve aquellos valores que se encuentren en el primer y segundo set
# print(primer - segundo) # // El caracter - me sirve de diferencia, trayendo unicamente aquellos valores que no se repiten en mi primer set con diferencia del segundo
# print(primer ^ segundo) # // El caracter ^ me sirve para diferenciar dos sets y trayendo los valores que no se repitan de dicha comparación

if 6 in segundo:
    print("Hola mundo")
