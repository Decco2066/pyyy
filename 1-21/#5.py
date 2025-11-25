"""
Ejercicio 2: Edad + Nombre
Objetivo: Guarda el nombre y la edad de una persona. Imprime un mensaje como:
Hola, me llamo Ana y tengo 20 años.
"""
edad = int(input("Ingrese su edad: "))
nombre = input("Ingrese su nombre: ")

es_mayor = edad >= 18

print(f"Hola {nombre}, tienes {edad} años.")
print(f"¿Eres mayor de edad?: {es_mayor}")

