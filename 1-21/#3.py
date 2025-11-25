"""EJERCICIO: Calculadora de suma simple
Le pida al usuario dos números.
Los sume.
Imprima el resultado de la suma con un mensaje claro.
"""
print("Ingrese 3 numeros: ")

numero1 = int(input("Numero 1: "))  
numero2 = int(input("Numero 2: "))
numero3 = int(input("Numero 3:"))
suma=(numero1+numero2+numero3)
promedio=(suma/3)
print(f"El promedio de esos numeros es: {promedio}")