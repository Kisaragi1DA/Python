try:
    n1 = int(input("Agrega un primer numero: "))
except Exception as e:
    print("Error agrega un numero entero")
# else: # else se ejecuta siempre y cuando no se hayan tenido errores
    # print("No ocurrio ningun error")
finally:  # finally se ejecuta haya o no tenido errores mi bloque
    print("Ejecucución completada")
