"""
Pedir al usuario que ingrese edades de varias personas. Si escribe algo que no es un número,
mostrar un mensaje de error pero seguir pidiendo datos. Al final, mostrar las edades registradas y su promedio.

Crear una lista vacía para edades.
Mientras el usuario no escriba "fin":
Pedir una edad.
Usar try-except para convertir a entero.
Si no es válida, mostrar mensaje y continuar.
Si es negativa, también ignorarla.
Si es válida, agregarla a la lista.
Mostrar lista de edades y promedio.
"""
edades=[]

while True:
    entrada=int(input("Ingrese una edad(o fin para terminar): "))
    if entrada.lower() =="fin":
        break
    
    try:
        edad=int(entrada)
        if edad<0:
            print("La edad no puede ser negativa: ")
        continue
    except ValueError:
        print("Entrada inválida. Debes ingresar un número.")
        
    
    edades.append(edad)
    
if edades:
    promedio = sum(edades) / len(edades)
    print(f"\nEdades registradas: {edades}")
    print(f"Promedio de edades: {promedio:.2f} años")
else:
    print("No se ingresaron edades válidas.")    