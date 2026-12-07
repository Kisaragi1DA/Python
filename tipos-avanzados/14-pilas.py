pila = []
pila.append(1)
pila.append(2)
pila.append(3)
print(pila)
ultimoElemento = pila.pop()
print(ultimoElemento)
print(pila[-1])  # Acceso al ultimo elemento de mi pila con el indice

pila.pop()
pila.pop()

if not pila:
    print("Pilas vaias")
