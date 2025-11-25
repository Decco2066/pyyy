persona = {
    "nombre": "Luis",
    "edad": 30,
    "ciudad": "Madrid"
}

print(persona["nombre"])  # Luis
persona["edad"] = 31
persona["profesión"] = "Ingeniero"

del persona["ciudad"]

print(persona)