class Coordenadas:

    def __init__(self, lat, lon):
        self.lat = lat
        self.lon = lon

    def __eq__(self, otro):
        return self.lat == otro.lat and self.lon == otro.lon

    def __lt__(self, other):
        return self.lat + self.lon < other.lat + other.lon

    def __le__(self, other):
        return self.lat + self.lon <= other.lat + other.lon


cords1 = Coordenadas(45, 27)
cords2 = Coordenadas(45, 27)

# print(cords1)
# print(cords2)
# print(cords1 == cords2)  # Si yo imprimiera la comparación de estas dos coordenadas me saldria que es falso porque no me compara su contenido, si no más bien su espacio como objeto
# Para comparar su contenido tendria que definirlo con un metodo.

# Con el nuevo metodo eq (equal) ahora si me compara contenido y este metodo tambien automaticamente me da el ne (not equal)
print(cords1 != cords2)
# Ahora usamos un metodo de menor que y automaticamente se crea el de mayor que
print(cords1 < cords2)
# Metodo de menor o igual que
print(cords1 <= cords2)
