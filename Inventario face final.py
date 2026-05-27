#Santiago Puentes Reuto
#Fundamentos de Programacion
#curso (213022A_2201)

inventario = [
    [101, "Arroz", 3, 10],
    [102, "Aceite", 15, 10],
    [103, "Azucar", 5, 8],
    [104, "Leche", 12, 12],
    [105, "Cafe", 1, 6]
]

# Función para calcular pedido
def calcular_pedido(actual, minimo):

    if actual < minimo:
        return minimo - actual

    else:
        return 0


print("LISTA DE PEDIDOS")

# Recorrer artículos
for articulo in inventario:

    nombre = articulo[1]
    actual = articulo[2]
    minimo = articulo[3]

    cantidad = calcular_pedido(actual, minimo)

    print(nombre, "-> Pedir:", cantidad)