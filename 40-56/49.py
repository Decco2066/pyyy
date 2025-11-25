



def calcular_propina(monto,porcentaje):
    propina=monto*(porcentaje/100)
    total=propina+monto
    return propina, total

while True:

    try:
        monto = float(input("Ingrese el total de su compra: "))
        porcentaje= float(input("Ingrese el porcentaje de la propina que desea dar: "))
        if monto<=0 or porcentaje<=0:
            print("Los datos deben ser positivos")
            continue
        break
    except ValueError:
        print("Por favor, ingrese un valor valido: ")
         
propina,total = calcular_propina(monto,porcentaje)

print(f"Su propina es de: {propina: .2f}$", f"\nSu total a pagar es de: {total: .2f}$", "\n¡Muchas Gracias por su Estadia!")