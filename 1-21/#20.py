"""
Trabajas en un laboratorio y necesitas registrar las temperaturas tomadas durante varios días. Luego, debes analizar los datos.
El usuario ingresará varias temperaturas (una por una).

Al ingresar "fin", el programa termina.
Mostrar:
Todas las temperaturas registradas.
La temperatura máxima.
La temperatura mínima.
El promedio de temperaturas.
"""

temperaturas = []

print("Registra las temperaturas. Escribe 'fin' para terminar.\n")

temperaturas = []

print("Registra las temperaturas. Escribe 'fin' para terminar.\n")

while True:
    entrada = input("Ingresa una temperatura: ").strip()
    
    if entrada.lower() == "fin":
        break
    
    # Suponemos que el usuario siempre escribe un número válido
    temp = float(entrada)
    temperaturas.append(temp)

# Mostrar resultados
if len(temperaturas) > 0:
    print("\nTemperaturas registradas:")
    for t in temperaturas:
        print(f"- {t}°C")
    
    print(f"\nTemperatura máxima: {max(temperaturas)}°C")
    print(f"Temperatura mínima: {min(temperaturas)}°C")
    print(f"Promedio de temperaturas: {sum(temperaturas)/len(temperaturas):.2f}°C")
else:
    print("No se registraron temperaturas.")
