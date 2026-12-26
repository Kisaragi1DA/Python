# Sin inyeccion de dependencias
# Si quisierasmos utilizar el metodo guardar con algo que no sea un usuario no podriamos hacerlo


import usuario


def guardar():
    usuario.guardar()

# Inyeccion de dependencias
# Nos permite reutlizar más el codigo
# Nos permite desacoplar el codigo para ser más facil de utilizar
# Escribir tests es más sencillo


def guardar(entidad):
    entidad.guardar()
