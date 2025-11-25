"""
Registrar los montos de ventas del día. Si el usuario escribe algo que no sea un número, 
el programa debe mostrar un mensaje de error y seguir pidiendo datos. Al final, se muestra:

La suma total de las ventas.
La cantidad de ventas registradas.
"""

ventas=[]

while True:
    añadir=input("Ingrese las ventas(o presione fin para finalizar): ")
    if añadir.lower()=="fin":
        break
    
    
    try:
        entrada=float(añadir)
        
        print("solo se perminten datos numericos:")
        ventas.append(entrada)
        
    
    except ValueError:
        print("Entrada invalida")
        
    
    
    
    
print("Las ventas son: ")
for n in ventas:
    print(f"- {n}")