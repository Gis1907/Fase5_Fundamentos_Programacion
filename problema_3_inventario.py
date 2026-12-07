# Fase 5 - Evaluacion Final POA
# Problema 3: Control de inventario y reabastecimiento
# Curso: Fundamentos de Programacion

# Matriz de inventario:
# [Codigo, Nombre, Stock actual, Stock minimo]

inventario = [
    ["A001", "Cuaderno", 12, 20],
    ["A002", "Lapiz", 50, 30],
    ["A003", "Borrador", 8, 15],
    ["A004", "Regla", 18, 18],
    ["A005", "Marcador", 5, 12]
]


# Funcion para calcular la cantidad a pedir
def calcular_cantidad_pedir(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Funcion para mostrar el reporte
def mostrar_reporte(matriz_inventario):

    print("\n===== REPORTE DE REABASTECIMIENTO =====")
    print("{:<10} {:<15} {:>15}".format(
        "Codigo", "Articulo", "Cantidad a pedir"))
    print("-" * 44)

    for articulo in matriz_inventario:

        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_pedir(
            stock_actual, stock_minimo)

        print("{:<10} {:<15} {:>15}".format(
            codigo, nombre, cantidad_pedir))

    print("-" * 44)


# Programa principal
mostrar_reporte(inventario)
