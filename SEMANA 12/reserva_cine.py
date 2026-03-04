# Crear la matriz 3x4 con todos los asientos libres (0)
asientos = [
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0]
]

# Mostrar estado actual
print("Estado actual de la sala:")
for i in range(3):
    for j in range(4):
        print(asientos[i][j], end=" ")
    print()

# Pedir fila y columna al usuario
fila = int(input("Ingrese la fila (0-2): "))
columna = int(input("Ingrese la columna (0-3): "))

# Verificar si el asiento está libre
if asientos[fila][columna] == 0:
    asientos[fila][columna] = 2
else:
    print("Ese asiento ya está reservado.")

# Mostrar sala actualizada
print("\nEstado actualizado de la sala:")
for i in range(3):
    for j in range(4):
        print(asientos[i][j], end=" ")
    print()