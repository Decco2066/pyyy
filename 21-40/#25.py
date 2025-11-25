"""
Pedir una lista de nombres al usuario, ignorar los que estén vacíos o tengan menos de 3 letras.

Crear una lista vacía para guardar nombres válidos.
Mientras se ingresa información:
Pedir al usuario un nombre.
Si el nombre está vacío o tiene menos de 3 letras, mostrar un mensaje y usar continue.
Si el nombre es "fin", romper el bucle.
Si no, guardar el nombre en la lista.
Mostrar la lista final de nombres.

"""

nombres=[]

while True:
    nombre=input("Ingrese un nombre (o ""fin"" para terminar): ").strip()
    if nombre.lower()== "fin":
        break
    if len(nombre)<3:
        print("Nombre demasiado corto. Se ingnora: ")
        continue
    
    nombres.append(nombre)
    

print("\nNombres válidos registrados:")
for n in nombres:
    print("-", n)