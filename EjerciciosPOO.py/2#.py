from abc import ABC, abstractmethod

class Encendible(ABC):
    @abstractmethod
    def encender(self):
        pass
    
    @abstractmethod
    def apagar(self):
        pass
        
class Medir(ABC):
    @abstractmethod
    def medir(self):
        pass
    
    
class LuzInteligente(Encendible):
    def __init__(self, nombre):
        self._nombre=nombre
        self._estado=False
    def encender(self):
        self._estado=True
        print(f"El dispositivo {self._nombre} esta encendido")
        
    def apagar(self):
        self._estado=False
        print(f"El dispositivo {self._nombre} esta apagado")
        
    @property
    def estado(self):
        return "Encendida" if self._estado else "Apagada"
    

class SensorTemperatura(Medir):
    def __init__(self, ubicacion):
        self.ubicacion=ubicacion
        
    def medir(self):
        import random
        temp=round(20 + random.random() * 10, 2)
        print(f"Temeperatura en {self.ubicacion}: {temp} °C")
        return temp
        
        
class Controlador:
    def __init__(self, dispositivo):
        self.dispositivo = dispositivo

    def activar(self):
        if isinstance(self.dispositivo, Encendible):
            self.dispositivo.encender()
        elif isinstance(self.dispositivo, Medir):
            self.dispositivo.medir()
            
luz_cocina = LuzInteligente("Luz de la cocina")
sensor_sala = SensorTemperatura("Sala")

control_luz = Controlador(luz_cocina)
control_sensor = Controlador(sensor_sala)

control_luz.activar()
print(luz_cocina.estado)

control_sensor.activar()