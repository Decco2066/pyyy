"""
Trabajas en una línea de producción. Se están registrando los pesos de varios productos.
Algunos productos vienen dañados y marcan como peso 0.
Tu tarea es:

Registrar solo los productos que no estén dañados (peso mayor que 0).
Mostrar cuántos productos válidos se procesaron.
Mostrar cuántos fueron rechazados por estar dañados.

"""

n=int(input("Cuantos productos se van a revisar? "))
validos=0
rechazados=0

for i in range (1,n+1):
    pesos=int(input(f"Ingrese el peso del producto #{i}: "))
    if pesos <=0:
        rechazados +=1
        continue
    else:
        print(f"Producto #{i} aceptado.")
        validos +=1
    
print(f"\nLos productos que fueron validos son: {validos}")
print(f"Los productos que fueron que fueron rechazados son: {rechazados}")