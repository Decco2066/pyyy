""" Gestion de Biblioteca Escolar"""


from abc import ABC, abstractmethod

class Biblioteca(ABC):
    def __init__(self):
        self.libros=[]
    @abstractmethod
    def mostrar_libro(self):
        pass
        
class BibliotecaConcreta(Biblioteca):
    def mostrar_libro(self):
        for libro in self.libros:
            print(libro)      
    
class Libros(Biblioteca):
    def __init__(self, titulo, autor, codigo, estado):
        super().__init__()
        self.titulo = titulo
        self.autor = autor
        self.codigo = codigo
        self.estado = estado
    
    def __str__(self):
        return f"{self.titulo} - {self.autor} (Código: {self.codigo}, Estado: {self.estado})"
    
    
    def mostrar_libro(self):
        for libro in self.libros:
            print(libro)
        
 
class Prestamo:
    def __init__(self, fecha_inicio, fecha_devolucion, estado):
        self.fecha_inicio = fecha_inicio
        self.fecha_devolucion = fecha_devolucion
        self.estado = estado 
 
  
class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre
  
  
        
class PersonalBibliotecario(Usuario):
    def __init__(self, nombre, administrador):
        super().__init__(nombre)
        self.administrador = administrador
        self.biblioteca = BibliotecaConcreta()
        
    def registrar_libro(self): #Mejorar y hacer las validaciones pertinentes
        while True:
            titulo = input("Ingrese el Nombre del libro. (o fin para terminar)")
            if titulo.lower()== "fin":
                break
            autor = input("Ingrese el nombre del autor del libro: ")
            codigo = int(input("Ingrese el codigo del libro: "))
            estado = input("Ingrese el estado del libro. (Disponible/Nodisponible)")
            terminar= input("¿Desea terminar de agregar libros? s/n ")
            if terminar == "n":
                break
            nuevo_libro=Libros(titulo, autor, codigo, estado)
            self.biblioteca.libros.append(nuevo_libro)
            
    
    def eliminar_libro(self):

        eliminar_libro = input("Ingrese el titulo del libro que desea eliminar: ")
        for libro in self.biblioteca.libros:
            if libro.titulo.lower()== eliminar_libro:
                self.biblioteca.libros.remove(libro)
            print(f"Libro '{eliminar_libro}' eliminado con éxito.")
            return
        print(f"Libro '{eliminar_libro}' eliminado con éxito.")
        
                
                

    def gestionar_libro():
        """ Codigo para gestionar libro"""
    
    def devoluciones():
        """Codigo para las devoluciones"""
        
                
class Estudiante(Usuario):
    def __init__(self, nombre, estudiante):
        super().__init__(nombre)
        self.estudiante = estudiante
        
    def tomar_libro():
        """Codigo para que el estudiante tome un libro"""


libro1 = Libros("1984", "George Orwell", "A001", "Disponible")        
biblioteca=Libros("f","","","")
biblioteca.libros.append(libro1)



biblioteca.mostrar_libro()

bibliotecario = PersonalBibliotecario("Ana", True)
bibliotecario.registrar_libro()
bibliotecario.biblioteca.mostrar_libro()


biblioteca.mostrar_libro()
bibliotecario.eliminar_libro()