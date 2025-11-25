"""
Guardar el nombre y la edad de una persona en una tupla, luego mostrar esa información.

Pedir al usuario su nombre.
Pedir al usuario su edad.
Crear una tupla con esos dos datos.
Mostrar la información usando los índices de la tupla.
"""
nombre=input("Ingrese su nombre: ")
edad= int(input("Ingrese su edad: "))

persona = (nombre, edad)

print(f"\nTu nombre es {persona[0]} y tienes {persona[1]} años.")