from pprint import pprint

string = "Pepe pecas pica papas"


def quitar_espacios(texto):
    return [char for char in texto if char != " "]


def contar_caracteres(lista):
    chars_dict = {}
    for char in lista:
        if char in chars_dict:
            chars_dict[char] += 1
        else:
            chars_dict[char] = 1
    return chars_dict


def ordenar(dict):
    return sorted(
        dict.items(),
        key=lambda key: key[1],
        reverse=True
    )


def mayores_tuplas(lista):
    maximo = lista[0][1]
    respuesta = {}
    for orden in lista:
        if maximo > orden[1]:
            break
        respuesta[orden[0]] = orden[1]
    return respuesta


def crea_mensaje(diccionario):
    mensaje = "Los que más se repiten son: \n"
    for key, valor in diccionario.items():
        mensaje += f"- {key} con {valor} repeticiones \n"
    return mensaje


sin_espacios = quitar_espacios(string)
contados = contar_caracteres(sin_espacios)
ordenados = ordenar(contados)
mayores = mayores_tuplas(ordenados)
mensaje = crea_mensaje(mayores)

print(mensaje)
