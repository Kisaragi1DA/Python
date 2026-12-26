from pathlib import Path

path = Path("rutas")

# path.exists() # Verifica que exista
# path.mkdir() # Crea el directorio
# path.rmdir() # Elimina el directorio pero cuando se confirne su contenido vacio
# path.rename("Ciclos")

# for p in path.iterdir(): # iteramos mi directorio de archivos en mi ruta dada
#     print(p)

# Iterar e imprimir si no son un directorio
archivos = [p for p in path.iterdir() if not p.is_dir]
# Selección de archivos que cumplen con un patron (para eso sive el metodo de glob)
archivos = [p for p in path.glob("*.py")]
# **/ agregarmos la extensión para poder hacer la busqueda dentro de toda mi ruta
archivos = [p for p in path.glob("**/*.py")]
# recursive hace la busqueda en toda la ruta sin necesidad de agregar la extensión **/
archivos = [p for p in path.rglob("*.py")]
print(archivos)
