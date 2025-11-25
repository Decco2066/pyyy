"""
Una persona está registrando los ingresos diarios de una tienda. Quiere ingresar cada ingreso del día, pero:

Si alguien escribe una palabra o algo no numérico, debe recibir un mensaje de error y continuar.
Si el ingreso es menor o igual a 0, debe mostrar una advertencia y saltar (usando continue).
Al final, quiere ver el total de ingresos, el número de días válidos, y el promedio.
"""

ingresos = []

while True:
    entrada = input("Ingrese ingreso del día (o 'fin' para terminar): ")

    if entrada.lower() == "fin":
        break

    try:
        ingreso = float(entrada)
    except ValueError:
        print("Entrada inválida. Solo se permiten números.")
        continue

    if ingreso <= 0:
        print("Ingreso no válido. Debe ser mayor que cero.")
        continue

    ingresos.append(ingreso)

# Resultados
print("\n--- Resumen de ingresos ---")
print(f"Días registrados: {len(ingresos)}")
print(f"Total ganado: {sum(ingresos)}")
if ingresos:
    print(f"Promedio diario: {sum(ingresos)/len(ingresos):.2f}")
else:
    print("No se registraron ingresos válidos.")
