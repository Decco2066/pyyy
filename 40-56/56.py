"""Crear un programa que permita al usuario calcular:
El área de un círculo
El área de un triángulo rectángulo
La raíz cuadrada de un número
El valor redondeado hacia arriba y hacia abajo de un número
Usaremos funciones de math como:
"""
import math

print("Calculadora con modulo math.")
print("1. Area de un circulo.")
print("2. Area de un Triangulo.")
print("3. Raiz cuadrada.")
print("4. Redondear Numero.")

opcion=input("Elige una opcion (1-4): ")

if opcion=="1":
    radio=float(input("Ingrese el radio del circulo: "))
    area= math.pi *math.pow(radio,2)
    print(f"area del circulo: {area:.2f}")
    
elif opcion=="2":
    base=float(input("Ingrese la base del triangulo: "))
    altura=float(input("Ingrese la altura del triangulo: "))
    area=(base*altura)/2
    print(f"area del triangulo: {area}")
elif opcion =="3":
    numero = float(input("Ingresar un numero: "))
    raiz=math.sqrt(numero)
    print(f"raiz cuadrada:{raiz: .2f}")
elif opcion=="4":
    numero=float(input("Ingresa un numero decimal: "))
    arriba=math.ceil(numero)
    abajo=math.floor(numero)
    print(f"Redondeado hacia arriba: {arriba}")
    print(f"Redondeado hacia abajo: {abajo}")