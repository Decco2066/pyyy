"""
Crear una función que reciba un número y devuelva el doble de ese número.
Definir una función llamada doblar_numero.

La función recibe un número como parámetro.
Calcula el doble (numero * 2).
Devuelve ese valor.
En el programa principal, pedir un número al usuario.
Llamar a la función y mostrar el resultado.

"""
def doblar_numero(numero):
    doble_numero=numero*2
    
    return doble_numero

num=int(input("Escribe un numero: "))

resultado=doblar_numero(num)
print(f"El resultado de ese numero es: {resultado}")