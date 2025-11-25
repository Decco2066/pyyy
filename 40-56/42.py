"""
Crea un diccionario con información de una película:

título
año
director
Accede e imprime el título.
Cambia el año.
Agrega una nueva clave: "género".
Muestra el diccionario final.
"""

pelicula={
    "titulo": "Pulp Fiction",
    "año":1994,
    "director": "Tarantino",      
}

print(pelicula["titulo"])

pelicula["año"]=1995

pelicula["genero"]="crimen"

print(pelicula)
