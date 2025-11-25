"""
Crear un programa que represente una cafetera. La cafetera debe tener los siguientes datos:
Marca.
Capacidad (en tazas).
Nivel actual de café.
La cafetera debe poder:
Servir una taza (si hay suficiente café).
Mostrar cuántas tazas quedan.
"""
class Cafetera():
    def __init__(self,marca,capacidad,nivel):
        self.marca=marca
        self.capacidad=capacidad
        self.nivel=nivel
        
    def servir_taza(self):
        if self.nivel > 0:
            self.nivel -= 1
            print("¡Se ha servido una taza de café!")
            print(f"Tazas restantes: {self.nivel}")
        else:
            print("No queda café en la cafetera.")
        
    def mostrar_tazas(self):
        print(f"Quedan: {self.nivel} tazas")    


while True:
    marca=input("Ingrese la marca de la cafetera: ")
    capacidad=input("Ingrese la capacidad de la cafetera (L): ")
    nivel=input("Ingrese el nivel actual de la cafetera (Tazas 0-12): ")
    try:
        marca=marca.lower()
        capacidad=float(capacidad)
        nivel=float(nivel)
        break
    except ValueError:
        print("Entrada invalida ingrese de nuevo los datos")
 
            
cafe=Cafetera(marca,capacidad,nivel)        

print("\nLas especificaciones de la cafetera son:",  f"\nMarca: {marca}", f"\nCapacidad: {capacidad}", f"\nNivel: {nivel}")

while True:
    entrada=input("¿Desea servirse una taza de cafe? (si o no)")
    if entrada.lower()== "si":
        cafe.servir_taza()
        cafe.mostrar_tazas()
        if cafe==0:
            print("¡La cafetera se ha quedado sin cafe!.")
            break
    
    else:
        print("Que disfrute su cafe")
        break
    
