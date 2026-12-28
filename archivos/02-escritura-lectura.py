from pathlib import Path

# Creación de referencia a un archivo
archivo = Path("archivos/archivos-prueba.txt")
# Si queremos leer el archivo creamos una variable nueva donde expresemos la función read_text()
# La función split me sirve para dividir strings y agruparlos dentro de una lista: dentro de los () indicamos porque caracter queremos que se divida y al poner \n indicamos que lo haremos por cada salto de linea
# utf-8 es la codificación con la cual se lee el archivo
texto = archivo.read_text("utf-8").split("\n")
# Para modificar el texto lo tratamos como un listado e insertamos en un espacio que yo defina
texto.insert(0, "Hola mundo")
# Yo no puedo simpplemente pasar la variable de texto a mi escritura porque estoy tratando con un listado
# Lo que se requiere es juntar todos los elementos dentro de texto como un unico string
# Hacemos salto de linea para mi texto y usamos el metodo de join para unificar mi string, ademas indicamos el tipo de codificación
archivo.write_text("\n".join(texto), "utf-8")
