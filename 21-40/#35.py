"""
Estás ayudando a una tienda a registrar productos. Cada producto tiene un nombre y un precio. Los vas a guardar como tuplas en una lista. 
Luego, debes mostrar todos los productos, y al final, indicar cuántos cuestan más de 50 unidades monetarias.
"""
productos=[]


while True:
    nombre=input("Ingrese el nombre del producto: ")
    precio=input("Ingrese el Precio del producto: ")
    try:
        price=float(precio)
    except ValueError:
        print("Entrada no valida. Intente nuevamente: ")
        continue
        
        
    prod_tuple=(nombre,price)
    productos.append(prod_tuple)    
        
        
    while True:
        seguir = input("¿Desea seguir ingresando productos? (s/n): ").lower()
        if seguir == "s":
            break  # sale del while interno y sigue ingresando
        elif seguir == "n":
            exit_loop = True
            break  # sale del while interno y termina el bucle principal
        else:
            print("Entrada inválida. Por favor, ingrese 's' o 'n'.")

    if seguir == "n":
        break   
        
print(productos)
mayores_cincuenta = 0

for nombre,price in productos:
    if price > 50:
        mayores_cincuenta += 1

print(f"Los productos que cuestan mas de 50 son: {mayores_cincuenta}")

