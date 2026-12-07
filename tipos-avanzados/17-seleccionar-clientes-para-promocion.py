compras = {
    'Cliente1': 200,
    'Cliente2': 100,
    'Cliente3': 180
}

# // Identificar a los clientes que califican para promocion. Los clientes califican si el monto es mayor a 150 dolares. // Lista de IDS con los clientes que califican.
# // Aplicar descuento del 10% a clientes que calificaron a promocion. // Diccionario con IDS de clientes y sus montos ajustados despues del descuento.
# // Calcular el costo total de la promocion al sumar los descuentos aplicados de los clientes.


def aplicar_promicion(compras):
    clientes_con_promocion = [cliente for cliente,
                              monto in compras.items() if monto > 150]
    cuentas_cliente_con_promocion = {
        cliente: monto for cliente, monto in compras.items() if monto > 150}
    costo_promocion = 0
    for cliente, monto in cuentas_cliente_con_promocion.items():
        cuentas_cliente_con_promocion[cliente] = round(monto * 0.9, 2)
        costo_promocion += monto - cuentas_cliente_con_promocion[cliente]

    return [clientes_con_promocion, cuentas_cliente_con_promocion, costo_promocion]


cliente_promocion = aplicar_promicion(compras)

print(cliente_promocion)
