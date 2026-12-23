from pathlib import Path  # Ayuda a referenciar una ruta dentro de la maquina

# Path(r"C:\Archivos de Programa\Programacion")  # Ruta absoluta en Windows
# Path(r"/usr/bin")  # Ruta absoluta en linux
# Path()  # Crea una ruta dependiendo de donde nos encontremos
# Path.home()  # Crea una ruta al inicio del usuario
# Path("one/__init__.py")  # Crea una ruta a archivos (Ruta relativa)

path = Path("hola-mundo/mi-archivo.py")
path.is_file()  # Para saber si es un archivo
path.is_dir()  # Para saber si es un directorio o carpeta
path.exists()  # Para saber si existe

print(
    path.name,  # Nombre del archivo incluyendo su extensión
    path.stem,  # Nombre del archivo pero sin su extensión
    path.suffix,  # Extensión que tiene el archivo
    path.parent,  # Directorio padre de donde se genera la ruta
    path.absolute()  # Ruta completa de donde se encuentra ese path
)

p = path.with_name("doom.py")
print(p)
p = path.with_suffix(".exe")
print(p)
p = path.with_stem("buenas")
print(p)
