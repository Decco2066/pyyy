"""
Estás en una pequeña bodega revisando si hay productos en existencia.
Cada producto tiene una cantidad en inventario.
Tu tarea es registrar cuántos productos tienen stock agotado (es decir, cantidad 0).
"""

n=int(input("Cuantos productos quiere buscar? "))
agotados=0

for i in range (1,n+1):
    cantidad=int(input(f"ingrese la cantidad del producto #{i}: "))
    if cantidad ==0:
        agotados +=1
        
print(f"\nproductos agotados: {agotados}")