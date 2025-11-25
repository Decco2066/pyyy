"""
Registrar temperaturas durante varios días, calcular el promedio y mostrar cuántas veces estuvo por encima del promedio.

Crear una lista vacía para guardar temperaturas.
Pedir al usuario que ingrese temperaturas hasta escribir "fin".
Convertir cada entrada en número (usando float()).
Calcular el promedio de las temperaturas.
Recorrer la lista para contar cuántas veces fue mayor al promedio.
Mostrar los resultados.
"""

temperaturas= []
contador=0


while True:
    añadir=input("Ingrese la temperatura:")
    if añadir.lower()=="fin":
        break
    temp=float(añadir)
    temperaturas.append(temp)



promedio=sum(temperaturas)/len(temperaturas)
print(f"El promedio de las temperaturas es: {promedio}")

print("Las temperaturas que fueron mayores al promedio son: ")
for tem in temperaturas:
    if tem > promedio:
        contador+=1
        print(tem)

print(f"Un total de {contador}")  
  
  
  
print(f"Temperaturas: {temperaturas}")