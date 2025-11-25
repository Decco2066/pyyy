matriz = [
    [3,2,1],
    [4,5,2],
    [6,7,8] 
]

for fila in matriz:
    fila.sort()

print(matriz)

matriz = [
    [3,2,1],
    [4,5,2],
    [6,7,8] 
]
# Paso 1: aplanar la matriz
todos = [elemento for fila in matriz for elemento in fila]
print(todos)
# Paso 2: ordenar
todos.sort()

print("Todos los números ordenados:", todos)