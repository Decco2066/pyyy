"""
Crear una lista de tuplas (nombre, edad).
Recorrer la lista usando desempaquetado.
Mostrar un mensaje con el nombre y edad de cada persona.
Contar cuántas son mayores de edad (18 o más).

"""

# Lista de personas como tuplas (nombre, edad)
personas = [("Ana", 22), ("Carlos", 17), ("Luis", 30), ("Marta", 15)]

# Contador de mayores de edad
mayores_edad = 0

# Recorremos la lista usando desempaquetado
for nombre, edad in personas:
    print(f"{nombre} tiene {edad} años.")
    
    # Verificamos si es mayor de edad
    if edad >= 18:
        mayores_edad += 1

# Mostrar total de mayores de edad
print(f"\nHay {mayores_edad} personas mayores de edad.")