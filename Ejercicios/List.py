numeros=[]

while True:
    entrada=input("Ingrese los numeros o presione n para terminar: ")
    if entrada.lower()=="n":
        break
    try:
        numero=float(entrada)
        numeros.append(numero)
    except ValueError:
        print("Error Ingrese un dato valido.")
        
n= len(numeros)
for i in range(n):
    for j in range(0,n-i-1):
        if numeros[j]>numeros[j+1]:
            numeros[j],numeros[j+1]=numeros[j+1],numeros[j]


print(f"Lista de numeros: {numeros}")
        