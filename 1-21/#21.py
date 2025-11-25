"""
Estás haciendo una pequeña app de tareas. El usuario puede agregar tareas, verlas y marcar una como hecha (lo que la elimina de la lista).
Mostrar un menú con tres opciones:

Agregar tarea
Ver tareas
Marcar tarea como hecha
Guardar las tareas en una lista.
Cuando se marque una tarea como hecha, se elimina.
La opción de salir cierra el programa.

"""

tareas = []

while True:
    print("\n--- MENÚ DE TAREAS ---")
    print("1. Agregar tarea")
    print("2. Ver tareas")
    print("3. Marcar tarea como hecha")
    print("4. Salir")
    
    opcion = input("Elige una opción (1-4): ")

    if opcion == "1":
        nueva_tarea = input("Escribe la nueva tarea: ")
        tareas.append(nueva_tarea)
        print("Tarea agregada.")

    elif opcion == "2":
        if len(tareas) == 0:
            print("No hay tareas pendientes.")
        else:
            print("\nTareas pendientes:")
            for i, tarea in enumerate(tareas, start=1):
                print(f"{i}. {tarea}")

    elif opcion == "3":
        if len(tareas) == 0:
            print("No hay tareas que marcar como hechas.")
        else:
            for i, tarea in enumerate(tareas, start=1):
                print(f"{i}. {tarea}")
            numero = int(input("¿Qué número de tarea ya hiciste? "))
            if 1 <= numero <= len(tareas):
                tarea_hecha = tareas.pop(numero - 1)
                print(f"Tarea '{tarea_hecha}' eliminada.")
            else:
                print("Número no válido.")

    elif opcion == "4":
        print("Cerrando el programa. Hasta luego.")
        break

    else:
        print("Opción no válida. Intenta de nuevo.")

