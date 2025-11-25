"""
Crear una lista de tareas y luego eliminar la última tarea usando pop().
Después, mostrar cuál fue eliminada y cómo quedó la lista.

Crea una lista con al menos 4 tareas (strings).
Usa pop() para eliminar la última tarea.
Muestra la tarea eliminada.
Muestra la lista restante.
"""

tasks=["Study","Exercise","Clear", "Work", "Learning Spanish"]

final_task= tasks.pop()

print(final_task)

print(tasks)