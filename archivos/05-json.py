import json
from pathlib import Path

# escribir en JSON

# productos = [
#     {"id": 1, "name": "Surfboard"},
#     {"id": 2, "name": "Bicilceta"},
#     {"id": 3, "name": "Skate"},
# ]

# data = json.dumps(productos)
# Path("archivos/productos.json").write_text(data)

# leer json

data = Path("archivos/productos.json").read_text(encoding="utf-8")
productos = json.loads(data)

# modificar json

productos[0]["name"] = "Rockaleta"
Path("archivos/productos.json").write_text(json.dumps(productos))
