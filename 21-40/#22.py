"""
Crear una lista de productos y luego mostrarlos uno por uno.

Crear una lista vacía.
Pedir al usuario que ingrese productos uno por uno.
Usar un bucle para detener la entrada cuando escriba "fin".
Mostrar todos los productos que se ingresaron.
"""

producto=[]

while True:
    añadir=input("Ingrese un producto: ")
    if añadir=="fin":
        break    
    producto.append(añadir)
    
    
print("Su lista de productos es la siguiente: ")    
for p in producto:
    print(f"-{p}")

    
