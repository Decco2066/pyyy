"""Setter & Getters"""

class Persona():
    def __init__(self,nombre,edad):
        self._nombre=nombre
        self._edad=edad
        
    def get_nombre(self):
        return self._nombre
    
    def set_nombre(self,nuevo_nombre):
        self._nombre=nuevo_nombre
    
    
jhon= Persona("Jhan",19)
nombre=jhon.get_nombre()
print(nombre) #Se puede acceder desde adentro de la funcion.

"""print(jhon.__nombre)""" #Pero no desde aca.

jhon.set_nombre("juan")
nombre=jhon.get_nombre()
print(nombre)