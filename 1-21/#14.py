"""
Crear una función llamada analizar_nombre(nombre) que haga lo siguiente:

Verifique si el nombre tiene más de 5 letras (len()).
Verifique si comienza con una vocal (in o .startswith()).
Verifique si está todo en minúsculas (.islower()).
Luego debe devolver 3 resultados:
es_largo (bool): True si tiene más de 5 letras.
empieza_con_vocal (bool): True si comienza con una vocal.
todo_minusculas (bool): True si está todo en minúsculas.
"""

def analizar_nombre(nombre):
    es_largo = len(nombre) > 5
    empieza_con_vocal = nombre[0].lower() in 'aeiou'
    todo_minusculas = nombre.islower()
    
    return es_largo, empieza_con_vocal, todo_minusculas

# Parte principal del programa
nombre_usuario = input("Ingresa tu nombre: ")

# Llamamos a la función y guardamos los resultados
largo, vocal, minusculas = analizar_nombre(nombre_usuario)

# Mostramos los resultados
print(f"\n¿El nombre tiene más de 5 letras?: {largo}")
print(f"¿El nombre empieza con una vocal?: {vocal}")
print(f"¿El nombre está todo en minúsculas?: {minusculas}")