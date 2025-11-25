def calcular_edad(año_nacimiento):
    edad=2025-año_nacimiento
    return edad

nacimiento=int(input("¿En que años naciste?"))
edad=calcular_edad(nacimiento)
print(f"Tienes {edad} años.")


