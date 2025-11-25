"""
Registrar productos con su nombre y precio, y almacenarlos como tuplas dentro de una lista. 
Al final, mostrar todos los productos ingresados.

Crear una lista vacía llamada productos.
Usar un bucle while para pedir al usuario:
Nombre del producto.
Precio del producto.
Guardar cada producto como una tupla (nombre, precio) y agregarla a la lista.
Detener el bucle si el usuario escribe "fin" como nombre.
Mostrar todos los productos ingresados.
"""

productos=[]

while True:
    nombre=input("Ingrese el nombre del producto(o fin para terminar)")
    if nombre.lower()=="fin":
        break
    try:
        precio=float(input("Ingrese el precio del producto o fin para terminar: "))
        
    except ValueError:
        print("Accion invalida intente de nuevo")
        continue
        

    producto = (nombre, precio)
    productos.append(producto)

print("\nProductos registrados:")
for nombre, precio in productos:
    print(f"- {nombre}: ${precio}")
