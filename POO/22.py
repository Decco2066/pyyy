"""Metodos Especiales"""

class Persona:
    def __init__(self,nombre,edad):
        self.nombre=nombre
        self.edad=edad
        
    def __str__(self):
        return (f"Nombre:{self.nombre}, Edad: {self.edad}")
    
p=Persona("Ana", 25)
print(p)