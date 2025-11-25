"""
Eres responsable del sistema de entrada de una oficina pequeña. El sistema debe permitir el ingreso de empleados ingresando sus nombres.
El proceso se repite hasta que llegue la palabra clave "salir", lo cual indica que ya no hay más empleados por registrar ese día.
"""

contador = 0

while True:
    nombre = input("Ingrese el nombre del empleado (o escriba 'salir' para terminar): ").strip()

    if nombre == "":
        continue

    if nombre.lower() == "salir":
        break

    print(f"Bienvenido, {nombre}")
    contador += 1

print(f"\nCantidad total de empleados que ingresaron: {contador}")
