"""
Trabajas en una tienda y estás registrando el valor de cada pedido que entra.
No sabes cuántos pedidos serán exactamente, pero cuando el operador ingrese 0, eso significa que el turno ha terminado.
Tu tarea es:

Sumar el total recaudado en pedidos válidos (> 0).

Rechazar y contar cualquier pedido con valor negativo (error).

Finalizar el programa cuando el operador escriba 0.

"""
validos=0
rechazado=0
total=0
while True:
    valor_pedido=int(input("Ingrese el valor del pedido:"))
    if valor_pedido==0:
        print("Operación terminada")
        break
    elif valor_pedido >0:
        print("Producto aprobado")
        validos +=1
        total+=valor_pedido
    else:
        print("ERROR. Producto rechazado")
        rechazado+=1

print(f"Total del valor de los productos: {total}")        
print(f"\nLos productos que fueron validos son: {validos}")
print(f"Los productos que fueron que fueron rechazados son: {rechazado}")

    