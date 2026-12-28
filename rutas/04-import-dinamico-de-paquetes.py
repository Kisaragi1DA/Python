from pathlib import Path


path = Path()  # La variable de path es en base a la ruta en la cual nos encontramos actualmente

# Lista de paths en base a listas de comprensión
paths = [p for p in path.iterdir() if p.is_dir()]

dependencias = {
    "db": "base de datos",
    "api": "esta es la api",
    "graphql": "esto es graphql"
}


def load(p):
    paquete = __import__(str(p).replace("/", "."))
    try:
        paquete.init(**dependencias)
    except:
        print("el paquete no tiene funcion init")


# Load se encarga de iterar los pads e importarlos a parte de ejecutar los metodos de init
list(map(load, paths))
