"""
Calculadora de sueldo neto
Ingresas salario base, descuentos (porcentaje) y bonificación. La función devuelve el sueldo final.
"""
def calcular_sueldo(salario,porcentaje,bonificacion):
    descuento=(porcentaje/100)*salario
    sueldo_neto=salario-descuento+bonificacion
    return sueldo_neto


while True:
    try:
        salario = float(input("Ingrese el salario: "))
        break
    except ValueError:
        print("Dato inválido. Ingrese un número para el salario.")
while True:
    try:
        porcentaje = float(input("Ingrese el porcentaje del descuento: "))
        break
    except ValueError:
        print("Dato inválido. Ingrese un número para el porcentaje.")
while True:
    try:
        bonificacion = float(input("Ingrese la bonificación: "))
        break
    except ValueError:
        print("Dato inválido. Ingrese un número para la bonificación.")

salario_final=calcular_sueldo(salario,porcentaje, bonificacion)
print(f"Su sueldo final es de : {salario_final: .2f}$")
