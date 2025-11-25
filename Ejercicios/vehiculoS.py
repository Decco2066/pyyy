import pickle
class Vehiculo:
    def __init__(self, marca, modelo, anio, puertas):
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
        self.puertas = puertas

    def mostrar_info(self):
        return f"{self.marca} {self.modelo} {self.anio} - {self.puertas} puertas "

# --- SERIALIZACIÓN ---
# Creamos algunos objetos
auto1 = Vehiculo("Toyota", "Corolla", 2022, 4)
auto2 = Vehiculo("Mazda", "3", 2021, 4)
auto3 = Vehiculo("Chevrolet", "Spark", 2019, 5)

# Guardamos la lista de objetos en un archivo binario
vehiculos = [auto1, auto2, auto3]
with open("vehiculos.pkl", "wb") as archivo:
    pickle.dump(vehiculos, archivo)

print("Vehículos serializados en 'vehiculos.pkl' ")

# --- DESERIALIZACIÓN ---
# Leemos el archivo binario y recuperamos los objetos
with open("vehiculos.pkl", "rb") as archivo:
    vehiculos_recuperados = pickle.load(archivo)
print("\nVehículos deserializados:")
for v in vehiculos_recuperados:
    print(v.mostrar_info())