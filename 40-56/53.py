def conversor_temperatura(valor, unidad):
    if unidad=="F":
        fahrenheit=(9/5)*(valor+32)
        return fahrenheit
    elif unidad=="C":
        celcius=(5/9)*(valor-32)
        return celcius
    else:
        return None,"No se registro ninguna unidad"
    
    
while True:
    try:
        valor=float(input("Ingrese un valor: "))
        unidad=input("Ingrese la unidad ¿Grados celcius o Fahrenheit?: (C/F)").upper()
        if unidad in ["C","F"]:
            resultado=conversor_temperatura(valor,unidad)
            print(f"La temperatura convertida es: {resultado:.2f}")
            break
        else:
            print("Entrada no valida")
    except ValueError:
        print("Por favor ingrese un dato numerico.")
    