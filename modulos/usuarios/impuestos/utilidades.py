from ..gestion.crud import guardar  # Import relativo


def pagando_impuestos():
    print("Pagando los impuestos")
    guardar()

# En este caso se importo una funcion de un subpaquete que se encontraba más arriba en la jerarquia
# Para ello ponemos from .. (Los dos puntos me ayudan a ir subiendo en la jerarquia)
