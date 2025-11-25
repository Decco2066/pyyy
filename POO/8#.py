"""
Planteamiento del ejercicio (Herencia en Videojuegos):
Vas a crear un sistema para representar personajes de videojuegos.


Clase base:                                      Objetivo:               
Personaje:                                       Crear un guerrero y un mago con distintos atributos.
Atributos:                                       Mostrar sus datos con presentarse().
nombre                                           Ejecutar sus habilidades especiales (atacar() o lanzar_hechizo()).
nivel
salud
Métodos:
presentarse(): muestra los datos del personaje.

Clases hijas:
Guerrero (hereda de Personaje)
Atributo extra:
fuerza
Método:
atacar(): muestra un mensaje indicando que ataca con su fuerza.

Mago (hereda de Personaje)
Atributo extra:
mana
Método:
lanzar_hechizo(): muestra un mensaje indicando que lanza un hechizo usando su mana.
"""

class Personaje:
    def __init__(self,nombre,nivel,salud):
        self.nombre=nombre
        self.nivel=nivel
        self.salud=salud
    def presentarse(self):
        print(f"Nombre: {self.nombre}, Nivel: {self.nivel}, Salud: {self.salud}")
        

class Guerrero(Personaje):
    def __init__(self, nombre, nivel, salud,fuerza):
        super().__init__(nombre, nivel, salud)
        self.fuerza=fuerza
    
    def presentarse(self):
        super().presentarse()
        print(f"Fuerza: {self.fuerza}")
        
    def ejecutar_ataqueG(self):
        print(f"Ejecutando ataque {self.fuerza} De daño.")
        
        
class Mago(Personaje):
    def __init__(self, nombre, nivel, salud,mana):
        super().__init__(nombre, nivel, salud)
        self.mana=mana
    
    def presentarse(self):
        super().presentarse()
        print(f"Mana: {self.mana}")
    def ejecutar_ataqueM(self):
        print(f"Atacando. {self.mana} de daño.")
        

Guerrero1=Guerrero("ROGER",12,100,32)
Mago1=Mago("Loyd",14,110,55)

Guerrero1.presentarse()
Mago1.presentarse()


while True:
    ejecutar=input("Desea ejecuar el ataque de mago? (Si/No)")

    if ejecutar.lower()=="si":
        Mago1.ejecutar_ataqueM()
        break
    
print("Siguiente turno--->Guerrero")  
    
while True:
    ejecutar=input("Desea ejecuar el ataque de Guerrero? (Si/No)")

    if ejecutar.lower()=="si":
        Guerrero1.ejecutar_ataqueG()
        break