"""Crear dos funciones:

es_par(numero) → retorna True si el número es par, False si es impar.

es_positivo(numero) → retorna True si el número es positivo, False si es negativo.

Luego pedir al usuario un número y mostrar si es par/impar y positivo/negativo.
"""

def es_par(numero):
    par= numero %2==0
    return par

def es_positivo(numero):
    pos=numero>0
    return pos

num=int(input("Escriba un número: "))

num_par=es_par(num)
num_positivo= es_positivo(num)

if num_par:
    print("El número es par.")
else:
    print("El número es impar.")

if num_positivo:
    print("El número es positivo.")
elif num == 0:
    print("El número es cero.")
else:
    print("El número es negativo.")