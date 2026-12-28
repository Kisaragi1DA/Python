from io import open

# escritura

# texto = "Hola mundo"

# // La w me indica que es de escritura y si este archivo no existe python lo crea
# archivo = open("archivos/hola-mundo.txt", "w")
# archivo.write(texto)  # // Insertamos el texto
# archivo.close()  # // Recordar cerrar mi archivo para que no se quede abierto ocupando la memoria

# lectura

# archivo = open("archivos/hola-mundo.txt", "r")  # // La r me indica por lectura
# texto = archivo.read() # // Función de lectura
# archivo.close()
# print(texto)


# lectura como lista

# archivo = open("archivos/hola-mundo.txt", "r")
# texto = archivo.readlines()
# archivo.close()
# print(texto)

# with y seek

# // La instrucción de with se encargara de cerrar los archivos de manera automatica
# // Con with usamos dos metodos magicos __enter__ y __exit__
# // Enter se ejecuta al abrir el archivo y exit al terminar de ejecutar todo lo que se encuentre dentro de with
# with open("archivos/hola-mundo.txt", "r") as archivo:
#     # // lectura de lineas cargada a toda la memoria
#     print(archivo.readlines())
#     # // Con seek acomodamos el puntero de lectura en la linea donde queremos que empiece
#     archivo.seek(0)
#     for linea in archivo:  # // lectura de una linea a la vez
#         print(linea)


# agregar

# archivo = open("archivos/hola-mundo.txt", "a+") # // Agregamos sin eliminar
# archivo.write("Chao mundo")
# archivo.close()

# lectura y escritura

with open("archivos/hola-mundo.txt", "r+") as archivo:  # El metodo de lectura y escritura es r+
    # Leemos todas las lineas y lo convertimos en lista pero a la vez el puntero se mueve hasta el final
    texto = archivo.readlines()
    # Si queremos reemplazar algo al principio de mi archivo lo ajustamos con mi puntero
    archivo.seek(0)
    texto[0] = "Gato maullando"
    # Con writelines() me deja escribir una lista dentro de mi archivo
    archivo.writelines(texto)
