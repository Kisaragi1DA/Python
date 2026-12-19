class Lista(list):
    def prepend(self, item):
        self.insert(0, item)


lista = Lista([1, 2, 3])

lista.append(4)


# lista.insert(0,0)
# Es lo mismo que mi metodo de arriba pero lo he definido como un metodo dentro de mi clase
lista.prepend(0)

print(lista)
