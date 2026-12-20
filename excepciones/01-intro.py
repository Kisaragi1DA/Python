try:  # Le dice a Python: "intenta ejecutar este bloque de código, y si algo falla, no te detengas con un error feo; en su lugar, salta al bloque except"
    n1 = int(input("Agrega un numero: "))
except:  # Si ocurrió cualquier error dentro del try, Python se salta lo que faltaba y ejecuta este bloque.
    print("Ocurrio un error")
