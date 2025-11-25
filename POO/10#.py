"""POLIMORFISMO"""
class animal():
    def sonido(self):
        pass

class Gato(animal):
    def sonido(self):
        return "Miau"
    
class Perro(animal):
    def sonido(self):
        return "Guau"
 
def hacer_sonido(animal):
    print(animal.sonido())


gato=Gato()    
print(gato.sonido())

perro=Perro()
print(perro.sonido())

hacer_sonido(perro)