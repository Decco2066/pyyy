"""
Un profesor quiere calcular la nota final de un estudiante con base en tres componentes:

Tareas (40%)
Examen parcial (30%)
Examen final (30%)

Debes hacer un programa que:
Solicite al usuario las tres notas.
Verifique que cada nota esté entre 0 y 100.
Use una función para calcular la nota final.
Devuelva también un mensaje indicando si el estudiante:

 "Aprobó" si la nota final es >= 60

 "Reprobó" si es < 60
"""

def calcular_nota_final(tareas, parcial, final):
    
    for nota in (tareas, parcial, final):
        if nota < 0 or nota > 100:
            return None, " Error: todas las notas deben estar entre 0 y 100."
    
    # Calcular la nota final
    nota_final = (tareas * 0.4) + (parcial * 0.3) + (final * 0.3)
    
    
    if nota_final >= 60:
        estado = "Aprobado"
    else:
        estado = "Reprobado"
    
    return round(nota_final, 2), estado



while True:
    try:
        tareas = float(input("Ingrese la nota de tareas (0 a 100): "))
        parcial = float(input("Ingrese la nota del examen parcial (0 a 100): "))
        final = float(input("Ingrese la nota del examen final (0 a 100): "))
        break
    except ValueError:
        print("Por favor, ingrese solo números válidos.\n")



nota, resultado = calcular_nota_final(tareas, parcial, final)

if nota is None:
    print(resultado)  
else:
    print(f"\nTu nota final es: {nota}")
    print(f"Resultado: {resultado}")
