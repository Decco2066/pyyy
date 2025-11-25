"""
crear una función que ayude a las personas a calcular su IMC a partir de su peso y estatura, y que les diga en qué rango se encuentran: bajo peso, normal, sobrepeso u obesidad.
"""
def calcular_imc(altura, peso):
    if altura <=0 or peso <=0:
        return None, "Error. El peso y la altura deben ser numero positivos."
    
    imc= peso/(altura**2)
    
    if imc < 18.5:
        print("Su imc es bajo de peso")
    elif imc < 25:
        print("Su imc es normal")
    elif imc < 30:
        print("Su imc está en sobrepeso")
    else:
        print("Su imc está en obesidad")
        
    return imc, "Su imc está en obesidad"

altura = float(input("Ingrese su altura: "))
peso =float(input("Ingrese su peso: "))

imc, mensaje = calcular_imc(altura, peso)
print(f"{mensaje} (IMC: {imc:.2f})")



