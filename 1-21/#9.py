"""
Estás haciendo un sistema donde los empleados deben registrar su correo electrónico.
Pero muchos se equivocan o dejan el campo vacío. Tu tarea es asegurarte de que el correo contenga el carácter "@", y seguir pidiéndolo hasta que sea válido.
"""

while True:
    correo=input("Ingrese su correo electronico: ").strip()
    if "@" in correo:
        print("correo permitido")
        break
    else:
        print("correo no permitido")
        
correos = [
    "juan.perez@example.com",
    "maria123gmail.com",      # inválido
    "sofia@empresa.com",
    "admincorreo.com",        # inválido
    "carlos@ventas.org"
]

for correo in correos:
    if "@" not in correo:
        print(f"Correo inválido: {correo} (saltando)")
        continue  # saltamos este y pasamos al siguiente

    print(f"Correo válido: {correo}")