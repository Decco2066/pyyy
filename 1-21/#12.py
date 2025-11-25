"""
Pedir al usuario una frase y mostrar:

Cuántos caracteres tiene (usando len()).
Qué tipo de dato es la frase (type()).
La frase sin espacios al principio ni al final (.strip()).
La misma frase en mayúsculas y en minúsculas.
"""

frase = input("Escribe una frase cualquiera: ")

# Contar caracteres
cantidad = len(frase)

# Mostrar tipo
tipo = type(frase)

# Limpiar espacios
frase_limpia = frase.strip()

# Mayúsculas y minúsculas
mayus = frase.upper()
minus = frase.lower()

# Imprimir resultados
print(f"\nTu frase tiene {cantidad} caracteres.")
print(f"Tipo de dato: {tipo}")
print(f"Frase sin espacios alrededor: '{frase_limpia}'")
print(f"En mayúsculas: {mayus}")
print(f"En minúsculas: {minus}")
