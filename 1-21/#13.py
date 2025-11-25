def analizar_frase(frase):
    cantidad=len(frase)
    tipo=type(frase)
    frase_limpia=frase.strip()
    mayus=frase.upper()
    minus=frase.lower()
    
    return cantidad,tipo,frase_limpia,mayus,minus

entrada= input("Escribe una frase cualquiera: ")

caracteres, tipo_dato, limpia, mayusculas, minusculas = analizar_frase(entrada)


print(f"\nTu frase tiene {caracteres} caracteres.")
print(f"Tipo de dato: {tipo_dato}")
print(f"Frase sin espacios alrededor: '{limpia}'")
print(f"En mayúsculas: {mayusculas}")
print(f"En minúsculas: {minusculas}")