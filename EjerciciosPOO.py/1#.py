"""Gestor de personajes

Crear un sistema en Python orientado a objetos donde puedas:

Crear personajes con atributos
Usar clases y herencia
Aplicar métodos especiales como __str__ y __add__
Manipular personajes en una lista (práctica libre)
"""
class Personaje:
    def __init__(self,nombre,salud,defensa,velocidad):
        self.nombre=nombre
        self.salud=salud
        self.defensa=defensa
        self.velocidad=velocidad
    
    def entrenar(self):
        self.salud+=1
        self.defensa+=1
        self.velocidad+=1
        
    def __str__(self):
        return f"Nombre: {self.nombre}// Salud: {self.salud} // Defensa: {self.defensa}// Velocidad: {self.velocidad}"
    
    
class Guerrero(Personaje):
    def __init__(self, nombre, salud, defensa, velocidad,fuerza):
        super().__init__(nombre, salud, defensa, velocidad)
        self.fuerza=fuerza
        
    def entrenar(self):
        super().entrenar()
        self.salud+=1
        self.defensa+=1
        self.velocidad+=1
        self.fuerza+=1
    
    def __str__(self):
        base = super().__str__()
        return f"{base}, fuerza: {self.fuerza}"        

class Mago(Personaje):
    def __init__(self, nombre, salud, defensa, velocidad, mana):
        super().__init__(nombre, salud, defensa, velocidad)
        self.mana=mana
        
    def entrenar(self):
        super().entrenar()
        self.salud+=1
        self.defensa+=1
        self.velocidad+=1
        self.mana+=1
    
    def __str__(self):
        base = super().__str__()
        return f"{base}, mana: {self.mana}" 

class GestorPersonaje:
    def __init__(self):
        self.personajes=[]
    
    def agregar_personaje(self, personaje):
        self.personajes.append(personaje)
        
    def mostrar_personajes(self):
        for personaje in self.personajes:
            print(personaje)
    
    def entrenar_todos(self):
        for personaje in self.personajes:
            personaje.entrenar()
        
    def entrenar_por_nombre(self, nombre):
        for personaje in self.personajes:
            if personaje.nombre == nombre:
                personaje.entrenar()
                print(f"{nombre} ha sido entrenado.")
                return
        print("Personaje no encontrado.")




Josep = Guerrero("Josep", 10, 8, 5, 10)
print(Josep)
Josep.entrenar()
print(Josep)

Marie=Mago("Marie", 8,5,7,12)
print(Marie)
Marie.entrenar()
print(Marie)

gestor = GestorPersonaje()
gestor.agregar_personaje(Josep)
gestor.agregar_personaje(Marie)

gestor.mostrar_personajes()

gestor.entrenar_por_nombre("Marie")
gestor.mostrar_personajes()