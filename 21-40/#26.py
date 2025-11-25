"""
Ejercicio 2: Registro de temperaturas (ignorar valores inválidos)
Objetivo: Pedir temperaturas al usuario. Ignorar los valores que no estén entre -50 y 50 grados. Mostrar el promedio de las temperaturas válidas.
"""

temperaturas=[]

while True:
    entrada=input("Ingrese las temperaturas(se ignoraran los valores que no esten entre -50 y 50 grados)")
    if entrada.lower()=="fin":
        break
    try:
        temp = float(entrada)
    except ValueError:
        print("Entrada inválida. Debe ser un número.")
        continue
    
        
    temp=float(entrada)
    if temp < -50 or temp > 50:
        print("Temperatura fuera de rango. Se ignora")
        continue
    
    temperaturas.append(temp)
    
if temperaturas:
    promedio = sum(temperaturas) / len(temperaturas)
    print(f"\nTemperaturas válidas: {temperaturas}")
    print(f"Promedio de temperaturas: {promedio:.2f}°C")
else:
    print("No se registraron temperaturas válidas.")
    