personas = [
    {"nombre": "Ana", "edad": 25},
    {"nombre": "Luis", "edad": 30},
    {"nombre": "Sofía", "edad": 22}
]

"""
Crear una lista llamada agenda.
Pedir al usuario que ingrese datos de varias personas (nombre, teléfono, email).
Guardar cada persona como un diccionario dentro de la lista.
Mostrar todos los contactos registrados.

Crear lista agenda = []

Mientras True:
    Pedir nombre, teléfono, email
    Crear diccionario {"nombre": ..., "telefono": ..., "email": ...}
    Agregar diccionario a la lista
    Preguntar si desea seguir
    Si responde "n", romper el bucle

Recorrer la lista y mostrar cada contacto
"""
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


while True:
    eliminacion=input("¿Desea eliminar un contacto? (presione s/n)" ).lower()
    if eliminacion=="n":
        break
    
    elif eliminacion=="s":
        nombre_eliminar=input("Ingrese el nombre que desea eliminar: ")
        encontrado=False
        
        for contacto in agenda:
            if contacto["nombre"]==nombre_eliminar:
                agenda.remove(contacto)
                print(f"\nContacto {nombre_eliminar} ha sido eliminado: ")
                encontrado=True
                break
        if not encontrado:
            print("El contacto no ha sido encontrado: ")
    else:
        print("Presione s/n")
            

    
while True:
    Busqueda=input("\nIngrese el nombre que desea buscar: ")
    encontrado=False

    for contacto in agenda:
        if contacto["nombre"].lower()==Busqueda.lower():
            print("Contacto encontrado: ")
            print(f"Nombre: {contacto['nombre']}")
            print(f"Teléfono: {contacto['telefono']}")
            print(f"Email: {contacto['email']}")
            encontrado = True
            break


    if not encontrado:
        print("\n contacto no encontrado")
    seguir= input("¿Desea seguir con la busqueda? presione s/n ").lower()
    if seguir !="s":
        break
        

for dic in agenda:
    print(dic)
    

print("\n Contactos registrados:")
for persona in agenda:
    print(f"Nombre: {persona['nombre']}, Teléfono: {persona['telefono']}, Email: {persona['email']}")
