"""
Crear una función que reciba el precio original de un producto y el porcentaje de descuento, y devuelva:

El valor descontado
El precio final

Ambos valores deben ser mayores a 0
El porcentaje no debe ser mayor a 100
"""

def calcular_precio(precio, porcentaje):
    descuento=(porcentaje/100)*precio
    total=precio-descuento
    return total,descuento

while True:

    try:
        precio=float(input("Ingrese el precio del producto: "))
        porcentaje=float(input("Ingrese el porcentaje de descuento:"))
        if precio<=0:
            print("El precio debe ser positivo")
            continue
        elif porcentaje <=0:
            print("El descuento debe ser positivo")
            continue
        elif porcentaje>=100:
            print("El porcentaje no debe ser mayor a 100: ")
            continue
        break
    except ValueError:
        print("Ingrese datos validos: ") 
        
        
total, descuento=calcular_precio(precio, porcentaje)

print(f"El descuento es del {descuento: .2f}",f"El total a pagar es de {total: .2f}")