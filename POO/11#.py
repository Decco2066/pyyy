"""ENCAPSULAMIENTO"""

class MiClase():
    def __init__(self):
        self.__atributo_privado="Valor"
    
class MiClase2():
    def __init__(self):
        self._atributo_privado="Hola" 
    def _hablar(self):
        print("¿como estas?")   
    
objeto=MiClase()
print(objeto.__atributo_privado)

objeto2=MiClase2()
print(objeto2._atributo_privado)