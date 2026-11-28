# Nombre del estudiante: Jessica Fernanda Seco Carreño
# Grupo: 213022_1042
# Programa: Ingenieria de Sistemas
# Codigo Fuente: Autoria Propia
# Programa para controlar el inventario de una empresa

# 1. Crear la matriz con los datos de los articulos
# Cada fila contiene: codigo, nombre, stock actual y stock minimo

inventario = [
    ["A001", "Arroz", 15, 30],
    ["A002", "Aceite", 25, 20],
    ["A003", "Azucar", 8, 25],
    ["A004", "Cafe", 10, 15],
    ["A005", "Leche", 40, 30]
]

# 2. Crear una funcion para calcular la cantidad a pedir

def calcular_reabastecimiento(stock_actual, stock_minimo):

    # Si el stock actual es menor al minimo, se calcula la diferencia
    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual

    # Si el stock es suficiente, no se necesita pedir
    else:
        cantidad_pedir = 0

    return cantidad_pedir


# 3. Recorrer la matriz y mostrar los resultados

print("========================================")
print("       INFORME DE INVENTARIO")
print("========================================")

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    # Llamar a la funcion para calcular las unidades necesarias
    cantidad = calcular_reabastecimiento(
        stock_actual, stock_minimo
    )

    # Mostrar los resultados de cada articulo
    print("Codigo:", codigo)
    print("Articulo:", nombre)
    print("Cantidad a solicitar:", cantidad)
    print("----------------------------------------")

print("Fin del informe de inventario")
