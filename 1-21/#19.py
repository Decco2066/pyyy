"""
Problema real: Imagina que estás creando un sistema para ayudar a alguien a organizar 
su lista de compras del supermercado.
El usuario irá ingresando productos uno por uno.
Si escribe "fin", el programa termina.
Luego, se imprimen todos los productos que ingresó.

Crear una lista vacía llamada compras.
Repetir mientras el usuario no escriba "fin":
Pedirle que ingrese un producto.
Si el producto es diferente de "fin", agregarlo a la lista.
Al terminar, imprimir la lista de productos.
"""
compras=[]

while True:
  
    
    añadir=input("Ingrese la lista de lo que quiere comprar: ")
    if añadir=="fin":
        break 
    compras.append(añadir)
    

    
print("\nLista de compras:")
for producto in compras:
    print(f"- {producto}")

# Mostrar cantidad total
print(f"\nTotal de productos: {len(compras)}")






