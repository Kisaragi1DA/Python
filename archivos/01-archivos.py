from pathlib import Path
from time import ctime  # Modifica la forma en que se expresa el tiempo de mis status


archivo = Path("archivos/archivos-prueba.txt")

# archivo.exists()
# archivo.rename()
# archivo.unlink()

# print(archivo.stat())

print("acceso", ctime(archivo.stat().st_atime))
print("modificación", ctime(archivo.stat().st_mtime))
print("creación", ctime(archivo.stat().st_ctime))
