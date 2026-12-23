# Importo funciones de otro archivo que tenga
from usuarios.impuestos.utilidades import guardar, pagando_impuestos  # Import absoluto

guardar()  # Priorizar solo importar las funciones que necesite para que no se interpongan a las de mi archivo

pagando_impuestos()


# Se creo una carpeta modulos para guardar mis paquetes
# En esta carpeta al agregar el __init__.py Python identifica que esa carpeta es un paquete
# Dentro de esta misma puedo guardar mis modulos

# Es una forma más eficiente para no estar generando cache fuera de esta. solo que al importar hacemos referencia ya no solo al archivo
# se hace referencia al paquete y al modulo from usuarios (paquete) acciones (modulo)

# Si queremos hacer subpaquetes repetimos el proceo y ahora referenciasmos
# usuarios (paquete) acciones (subpaquete) utilidades (modulo)

print(__name__)
