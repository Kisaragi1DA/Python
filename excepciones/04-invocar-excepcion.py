def division(n=0):
    if n == 0:
        raise ZeroDivisionError("Error, no se puede dividir entre 0", f"{n}")
    return 5 / n


try:
    division()
except ZeroDivisionError as e:  # Al imprimir e podemos ver todos los argumentos que le hayamos pasado previamente mi error o excepcion invocada
    print(e)
