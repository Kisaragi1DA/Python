espiritus = ["Puck", 
             "Beako", 
             "Rem", 
             "Shala", 
             "menor", 
             "Rem"
             ]

espiritus.insert(1, "Ram") # Inserta un valor dentro del indice
espiritus.append("Anastasia") # Inserta un valor al final de mi listado

espiritus.remove("Rem") # Elimina la primera ocurrencia en mi listado del elemento solicitado / Unicamente acepta valores, no acepta indices 
espiritus.pop(4) # Elimina un valor a traves del indice pero si se deja vacio, elimina el ultimo valor del listado 
del espiritus[5] # Uso de la palabra del para eliminar de un listado e indice un valor determinado
espiritus.clear() # Limpia mi listado por completo

print(espiritus)

