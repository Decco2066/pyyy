""" lista = [4, 2, 4, 5, 2, 4, 7, 5, 2]

# Crear diccionario vacío
conteo = {}

# Recorrer la lista y contar
for num in lista:
    if num in conteo:
        conteo[num] += 1
    else:
        conteo[num] = 1

# Mostrar resultado
print(conteo)



lista=[]

while True:
    n=input("Ingresar numeros:")

    if n == "terminar":
        break
    n=int(n)
    lista.append(n)
    
print(lista)
print(type(lista))

num_lista=int(input("Ingrese el numero"))
cd=0
for i in lista:
    if num_lista==i:
        cd+=1
        
print(f"El {num_lista} aparece {cd} veces") """


rango=[2,3,4,5,6,7]
suma=0
for i in rango:
    suma+=i
    
print(suma)