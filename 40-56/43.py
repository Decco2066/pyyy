"""
Crear un diccionario llamado usuario que almacene:

nombre
edad
país
profesión
"""

usuario={}


nombre=input("Ingrese su nombre: ")
usuario["nombre"]=nombre


while True:
    edad=input("Ingrese su edad: ")

    try:
        edades=float(edad)
    except ValueError:
        print("Solo se permiten numeros: ")
        continue
    usuario["edad"]=edades
    break




pais=input("Ingrese su pais: ")
usuario["pais"]=pais

profesion=input("Ingrese su profesion: ")
usuario["profesion"]=profesion


print(f"Hola {nombre}, tienes {edad} años, eres de {pais} y eres {profesion}")
    