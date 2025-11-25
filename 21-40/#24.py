nombres = []

while True:
    nombre = input("Ingrese un nombre (o escriba 'fin' para terminar): ").strip()

    if nombre.lower() == "fin":
        print("Registro finalizado.")
        break  # Salimos del bucle

    if nombre == "":
        print("Entrada vacía. Intenta de nuevo.")
        continue  # Ignoramos esta vuelta

    if any(char.isdigit() for char in nombre):
        print("El nombre contiene números, no será registrado.")
        pass  # No hacemos nada, pero seguimos
    else:
        nombres.append(nombre)  # Guardamos el nombre válido

print("\nLista de nombres registrados:")
for i, nombre in enumerate(nombres, start=1):
    print(f"{i}. {nombre}")
