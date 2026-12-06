
# PROBLEMA 3: CONTROL DE INVENTARIO Y REABASTECIMIENTO

# Matriz con los datos de los articulos
inventario = [
    ["A001", "Arroz", 10, 30],
    ["A002", "Aceite", 25, 20],
    ["A003", "Azucar", 5, 15],
    ["A004", "Cafe", 12, 25],
    ["A005", "Leche", 40, 30]
]

# Funcion para calcular la cantidad que se debe pedir
def calcular_reabastecimiento(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir


# Recorrer la matriz y mostrar los resultados
print("======================================")
print("       REPORTE DE INVENTARIO")
print("======================================")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    print("\nCodigo:", codigo)
    print("Articulo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock minimo:", stock_minimo)
    print("Cantidad a solicitar:", cantidad)

    if cantidad > 0:
        print("Estado: Necesita reabastecimiento")
    else:
        print("Estado: Stock suficiente")

print("\n======================================")
print("       FIN DEL REPORTE")
print("======================================")