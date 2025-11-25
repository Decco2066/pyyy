matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

contador = 0
for fila in matriz:
    contador += len(fila)

print("Cantidad total de elementos:", contador)

matriz = [
    [3,2,1],
    [4,5,2],
    [6,7,8] 
]

contador =0
for fila in matriz:
    contador +=len(fila)

print(contador)

total = sum(len(fila) for fila in matriz)
print("Cantidad total de elementos:", total)



contador = 0
for fila in matriz:
    for elemento in fila:
        contador += 1
        
matriz = [
    [3,2,1],
    [4,5,2],
    [6,7,8] 
]

print(contador)