# numeros = [1,2,3]

#feo
# primero = numeros[0]
# segundo = numeros[1]
# tercero = numeros[2]

# primero, segundo, tercero = numeros 
# print(primero, segundo,tercero) # De esta manera asignas un valor a cada variable de un listado

numeros = [1,2,3,4,5,6,7,8,9]
primero , segundo, *otros, penultimo, ultimo = numeros 
print(segundo, penultimo, otros)

# Vamos asignando valores a cada variable de acuerdo a la posición de mi listado pero al usar la expresión * yo estoy iterando un cantidad de valores a una sola variable
