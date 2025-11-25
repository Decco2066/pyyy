"""
Escribe un programa que imprima la tabla de multiplicar de un número entre 1 y 10.

"""

numero=int(input("¿De que numero quiere ver la tabla?"))
for i in range(1,11):
    print(f"{numero} x {i} = {numero * i}")