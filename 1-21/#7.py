"""
Imagina que estás llevando un registro manual de tus gastos diarios. Cada vez que haces un gasto, lo ingresas.
Cuando ya no tienes más gastos que registrar, escribes "0" para terminar

"""

total=0

while True:
    gastos=float(input("Ingrese un gasto o pulse 0 para cerrar: "))
   
    if gastos == 0:
        print("saliendo del programa")
        
        break
    
    total+=gastos

print(total)