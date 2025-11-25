"""
Estás desarrollando un programa sencillo para registrar coordenadas GPS de distintos puntos visitados durante una caminata. Cada punto tiene una latitud y longitud (dos valores flotantes). Queremos almacenarlas como tuplas y luego mostrarlas.

Pedir al usuario coordenadas (latitud y longitud).
Guardarlas en una tupla.
Almacenar las tuplas en una lista.
Mostrar todos los puntos al final.
"""
coordenadas=[]

while True:
    latitud= input("Ingrse la latitud:")
    longitud=input("Ingrese la longitud:")
    try:
    
        lat=float(latitud)
        lon=float(longitud)
    except ValueError:
        print("Solo se permiten numeros. Intente de nuevo")
        continue
    
    coordenada=(lat,lon)
    coordenadas.append(coordenada)
    
    seguir= input("¿Desea agregar otra coordenada? (s/n): ")
    if seguir.lower()=="n":
        break

print("\nCoordenadas registradas:")
for c in coordenadas:
    print(c)





