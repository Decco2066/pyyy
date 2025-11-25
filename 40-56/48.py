"""
Escribir una función que calcule cuánto debe dejar una persona de propina según el monto total de la cuenta y el porcentaje que desea dejar.

Crear una función calcular_propina(monto, porcentaje) que:
Verifique que el monto y el porcentaje sean números positivos.
Calcule la propina y el total a pagar.Devuelva ambos valores.
El usuario debe ingresar:
El monto de la cuenta.
El porcentaje de propina que desea dejar.
Mostrar un mensaje amigable con:
El valor de la propina.
El total a pagar.
"""
def calcular_propina(monto, porcentaje):
    if monto <=0 or porcentaje <=0:
        print("Error. El monto y porcentaje deben ser numeros positivos:" )
        return None,None 
    
    
    propina= monto*(porcentaje/100)
    total=propina + monto
    return propina, total

monto=float(input("Ingrese lo que va a pagar: "))
porcentaje=float(input("Ingrese el porcentaje la propina: "))

propina,total = calcular_propina(monto,porcentaje)


if propina is not None and total is not None:
    print(f"Su propina es de: {propina}$", f"\nSu total a pagar es de: {total}$", "\n¡Muchas Gracias por su Estadia!")


    