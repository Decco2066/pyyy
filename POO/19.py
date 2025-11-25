# class Animal:
#     def hacer_sonido(self):
#         pass  # No hace nada, espera que lo implementen las subclases

# class Perro(Animal):
#     def hacer_sonido(self):
#         return "Guau!"

# class Gato(Animal):
#     def hacer_sonido(self):
#         return "Miau!"

# # Funciona bien, pero nadie te obliga a implementar el método:
# class Pez(Animal):
#     pass  # Olvidamos hacer 'hacer_sonido'

# pez = Pez()
# print(pez.hacer_sonido())  # No hace nada, problema oculto


from abc import ABC, abstractmethod

class Animal(ABC):  # Hereda de ABC → Clase Abstracta
    @abstractmethod
    def hacer_sonido(self):
        pass  # Método abstracto → obligatorio en subclases

class Perro(Animal):
    def hacer_sonido(self):
        return "Guau!"

class Gato(Animal):
    def hacer_sonido(self):
        return "Miau!"

# Si intentas esto sin implementar el método, dará error:
class Pez(Animal):
    pass  # Error: no implementa 'hacer_sonido'

# perro = Perro()
# print(perro.hacer_sonido())
