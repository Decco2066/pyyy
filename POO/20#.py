from abc import ABC, abstractmethod
class Forma(ABC):
    @abstractmethod
    def area(self):
        pass


class Cuadrado(Forma):
    def __init__(self,lado):
        self.lado=lado
    
    def area(self):
        return self.lado * self.lado
    
class Circulo(Forma):
    def __init__(self, radio):
        self.radio=radio
        
    def area(self):
        return 3.1416 * self.radio *self.radio
    
cuadrado= Cuadrado(5)
print(cuadrado.area())
circulo=Circulo(3)
print(circulo.area())