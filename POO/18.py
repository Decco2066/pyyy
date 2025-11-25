""" Abstracción """

class Vehiculo:
    def __init__(self, marca, modelo, velocidad_maxima):
        self._marca = marca
        self._modelo = modelo
        self._velocidad_maxima = velocidad_maxima

    @property
    def marca(self):
        return self._marca

    @property
    def modelo(self):
        return self._modelo

    @modelo.setter
    def modelo(self, nuevo_modelo):
        if isinstance(nuevo_modelo, str) and nuevo_modelo.strip():
            self._modelo = nuevo_modelo
        else:
            print("Modelo inválido, no se ha cambiado.")

    def acelerar(self):
        return "Esta acelerando"

class Auto(Vehiculo):
    def acelerar(self):
        return "Esta acelerando normal"

class Motocicleta(Vehiculo):
    def acelerar(self):
        return "Esta acelerando rapido"


# Uso:
auto1 = Auto("Toyota", "nosexd", 32)
print(auto1.acelerar())
print(auto1.marca)

# Cambiar modelo correctamente:
auto1.modelo = "Corolla"
print(auto1.modelo)

# Intentar cambiar modelo con valor inválido:
auto1.modelo = ""
print(auto1.modelo)  # No cambió

moto1 = Motocicleta("Yamaha", "nosexd", 45)
print(moto1.acelerar())
