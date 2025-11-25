"""Decoradores"""

def decorador(funcion):
    def funcion_modificada():
        print("Antes de llamar a la funcion")
        funcion()
        print("Despues de llamar a la funcion")
    return funcion_modificada


def saludo():
    print("Hola Jhon como estas")


saludo_modificado=decorador(saludo)
saludo_modificado()

def mi_decorador(funcion_original):
    def nueva_funcion():
        print("Ejecutando antes de la función original...")
        funcion_original()
        print("Ejecutando después de la función original...")
    return nueva_funcion

@mi_decorador
def saludar():
    print("¡Hola, mundo!")

saludar()