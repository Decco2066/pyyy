"""
Crear una función que analice una palabra o frase y te diga:

Cuántos caracteres tiene (sin contar espacios).
Si empieza con una vocal.
Si la frase está en mayúsculas o minúsculas.

Crear una función analizar_texto(frase)
Quitar los espacios con replace(" ", "") y contar los caracteres
Revisar si el primer carácter es una vocal
Verificar si está todo en mayúsculas (isupper()) o minúsculas (islower())
Retornar toda la información
Mostrar los resultados con print()

"""

def analizar_texto(frase): 
    espacios = len(frase.replace(" ", ""))
    vocales = sum(1 for letra in frase.lower() if letra in "aeiou")
    empieza_con_vocal = frase[0].lower() in "aeiou"
    mayus = frase.isupper()
    minus = frase.islower()
    return espacios, vocales, empieza_con_vocal, mayus, minus

la_frase = input("Ingrese una frase: ")

numero_de_caracteres, numero_de_vocales, vocal, mayuscula, minuscula = analizar_texto(la_frase)

print(f"El número de caracteres (sin espacios) es: {numero_de_caracteres}")
print(f"El número de vocales es: {numero_de_vocales}")

if vocal:
    print("La frase empieza con vocal.")
else:
    print("La frase no empieza con vocal.")   
    
if mayuscula:
    print("La frase está en mayúsculas.")
elif minuscula:
    print("La frase está en minúsculas.")
else:
    print("La frase tiene mezcla de mayúsculas y minúsculas.")


