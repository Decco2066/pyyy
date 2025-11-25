"""
Ejercicio: Sistema de vehículos
Planteamiento:
Vas a crear un programa que simula un sistema de vehículos.

Clase base: Vehiculo
Atributos (encapsulados):
marca
modelo
velocidad_maxima

Métodos:
acelerar(): (método polimórfico que será sobrescrito en las hijas)
Getters y setters para velocidad_maxima.

Clases hijas:
Auto (hereda de Vehiculo)
Sobrescribe acelerar() para mostrar un mensaje de aceleración normal.

Motocicleta (hereda de Vehiculo)
Sobrescribe acelerar() para mostrar un mensaje de aceleración rápida.

Objetivo:
Crear un auto y una motocicleta.
Mostrar sus datos usando getters.
Probar los métodos acelerar() (polimorfismo).
Cambiar la velocidad máxima usando setters (encapsulamiento).

"""
class Vehiculo:
    def __init__(self,marca,modelo,velocidad_maxima):
        self._marca=marca
        self._modelo=modelo
        self._velocidad_maxima=velocidad_maxima
    
    def get_marca(self):
        return self._marca
        
    def acelerar(self):
        return "Esta acelerando"
        
        
class Auto(Vehiculo):
    def __init__(self, marca, modelo, velocidad_maxima):
        super().__init__(marca, modelo, velocidad_maxima)
        
    def acelerar(self):
        return "Esta acelerando normal"

class Motocicleta(Vehiculo):
    def __init__(self, marca, modelo, velocidad_maxima):
        super().__init__(marca, modelo, velocidad_maxima)
        
    def acelerar(self):
        return "Esta acelerando rapido"
    
    
auto1=Auto("Toyota","nosexd", 32)
print(auto1.acelerar())
marca=auto1.get_marca()
print(marca)

moto1=Motocicleta("Yamaha","nosexd", 45)
print(moto1.acelerar())