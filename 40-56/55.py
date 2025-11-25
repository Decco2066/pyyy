"""
Validador de notas de varios estudiantes
Ingresas los nombres y sus tres notas. La función calcula la nota final y muestra quién aprueba o no.
"""
def calculo_nota(dic):
    """Ingresar codigo aqui"""
    notas=dic["Nota"]
    promedio= sum(notas)/len(notas)
    return "aprobo" if promedio >=3.0 else "Reprobo"
            
        
    
notas = []

while True:
    nombre=input("Ingrese el nombre del estudiante: ")
    print("Ingrese las 3 notas (Notas de 0 a 5.0): ")
    nota_estudiante=[]
    for i in range (3):
        nota=int(input())
        nota_estudiante.append(nota)
        
    
    dic={
        "Nombre": nombre,
        "Nota": nota_estudiante                
    }
    dic["Estado"]=calculo_nota(dic)
    
    notas.append(dic)
    while True:
        confirmacion=input("Desea ingresar mas datos? (presione s/n): ").lower()
        if confirmacion in ("s","n"):
            break
        else:
            print("Por favor, responda solo con 's' o 'n'.")
    if confirmacion=="n":
        break
    
    




print("\nNotas registradas:\n")
for estudiante in notas:
    print(f"Nombre: {estudiante['Nombre']}")
    print(f"Notas: {estudiante['Nota']}")
    print(f"Estado: {estudiante['Estado']}")
    print("-" * 30)