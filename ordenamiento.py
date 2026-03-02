# --- PROGRAMA DE MATRIZ 5X5 ---

# 1. Concepto: Matrices o arreglos bidimensionales
# Inicializamos la matriz de 5x5 con ceros para reservar el espacio en memoria
matriz = [[0 for _ in range(5)] for _ in range(5)]

print("--- Registro de Datos en la Matriz ---")

# 2. Concepto: Bucles anidados para el ingreso de datos
# El bucle externo recorre las filas (i)
for i in range(5):
    # El bucle interno recorre las columnas (j)
    for j in range(5):
        # 3. Concepto: Ingreso de datos por consola
        valor = int(input(f"Ingrese el valor para la posición [{i}][{j}]: "))
        matriz[i][j] = valor

# 4. Mostrar los datos organizados en forma de tabla
print("\nMatriz ingresada (Forma de Tabla):")
print("-" * 100) # Línea decorativa

for i in range(5):
    for j in range(5):
        # Usamos \t (tabulación) para que las columnas queden alineadas
        print(matriz[i][j], end="\t")
    
    # Después de cada fila de 5 columnas, imprimimos un salto de línea
    print()

print("-" * 100)