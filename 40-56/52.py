
def determinar_nombre(agenda):
    for persona in agenda:
        if persona["nombre"].lower()=="jhon":
            return persona["nombre"]
    return None   


agenda=[]

while True:
    nombre=input("Ingresar nombre: ")
    telefono=int(input("Ingresar telefono: "))
    email=input("Ingresar email: ")
    dic={
        "nombre":nombre, 
        "telefono":telefono,
        "email":email       
    }
    
    agenda.append(dic)
    while True:
        confirmacion=input("¿Desea ingresar mas datos? (pulse s/n): ").lower()
        if confirmacion in ("s","n"):
            break
        else:
            print("Por favor, responda solo con 's' o 'n'.")
    if confirmacion == "n":
        break
    
print(agenda)

resultado = determinar_nombre(agenda)

if resultado:
    print("\nNombre encontrado:", resultado)
else:
    print("\nNo se encontró el nombre 'jhon' en la agenda.")