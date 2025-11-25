"""
Sistema de Biblioteca Digital

simular una biblioteca donde puedes:
Tener distintos tipos de libros (físicos y digitales)
Consultar información
Leer (simular)
Aplicar los principios:
"""

from abc import ABC, abstractmethod

class Leeible(ABC):
    @abstractmethod
    def leer():
        pass
    
class Descargable(ABC):
    @abstractmethod
    def descargar():
        pass
    

class LibroFisico(Leeible):
    def __init__(self, autor, titulo):
        self._autor= autor
        self._titulo= titulo
        

    def leer(self):
        print(f"Estás leyendo el libro físico '{self._titulo}' de {self._autor}")
        
    @property
    def titulo(self):
        return self._titulo
    
    @titulo.setter
    def titulo(self, nuevo_titulo):
        self._titulo = nuevo_titulo

class LibroDigital(Leeible, Descargable):
    def __init__(self, autor, titulo, formato):
        self._autor = autor
        self._titulo = titulo
        self._formato = formato

    def leer(self):
        print(f"Estás leyendo el libro digital '{self._titulo}' de {self._autor} en formato {self._formato}")

    def descargar(self):
        print(f"Descargando '{self._titulo}' en formato {self._formato}...")

    @property
    def titulo(self):
        return self._titulo

    @titulo.setter
    def titulo(self, nuevo_titulo):
        self._titulo = nuevo_titulo
    
    
class Lector:
    def __init__(self, recurso):
        self.recurso = recurso

    def acceder(self):
        if isinstance(self.recurso, Leeible):
            self.recurso.leer()
            
        if isinstance(self.recurso, Descargable):
            self.recurso.descargar()
            
    def guardar_datos(self, archivo):
        with open(archivo, "a", encoding="utf-8") as f:
            f.write("libro \n")
            f.write(f"Titulo: {self.recurso.titulo}\n")
            if hasattr(self.recurso, "_autor"):
                f.write(f"Autor: {self.recurso._autor}\n")
                
            f.write("\n")
            
        print(f"Libro guardado en {archivo}")
        
            
    
libro1=LibroFisico("Arroz", "Carne")
libro1.leer()
libro1.titulo="Cronica de una muerte anunciada"
libro1.leer()

lector1=Lector(libro1)
lector1.acceder()

libro2=LibroDigital("Isaac Asimov", "Fundación", "EPUB")
libro2.leer()

lector2=Lector(libro2)
lector2.acceder()

lector1.guardar_datos("libros.txt")
lector2.guardar_datos("libros.txt")