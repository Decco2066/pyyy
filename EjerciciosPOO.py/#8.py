"""Registrar Alumnos Basico"""



class Alumno:
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera
    
    def __str__(self):
        return f"Estudiate: {self.nombre}, Edad: {self.edad}, Carrera: {self.carrera}"
    
class Plataforma:
    def __init__(self):
        self.lista_estudiantes=[]
        
    def registrar_estudiante(self, alumno):
        self.lista_estudiantes.append(alumno)
    
    def eliminar_alumno(self, nombre):
        for alumno in self.lista_estudiantes:
            if alumno.nombre.lower() == nombre.lower():
                self.lista_estudiantes.remove(alumno)
                print(f"Estudiante: {nombre} eliminado.")
                return
            print("Alumno no encontrado.")
            
    def mostrar_estudiantes(self):
        if not self.lista_estudiantes:
            print("No se han registrado estudiantes.")
        else:
            for alumno in self.lista_estudiantes:
                print(alumno)
                
                
def pedir_datos():
    nombre = input("Ingrese el nombre del estudiante")
    edad = int(input("Ingrese la edad del estudiante."))
    carrera = input("Ingrese la carrera del estudiante.")
    return Alumno(nombre, edad, carrera)


plataforma = Plataforma()


while True:
    print("'\n--Menú--")
    print("1. Registrar Estudiante.")
    print("2. Eliminar Estudiante.")
    print("3. Mostrar Estudiante.")    
    print("4. Salir")    
    opcion = input("Seleccione una opción.")
    if opcion == "1":
        alumno = pedir_datos()
        plataforma.registrar_estudiante(alumno)
    elif opcion == "2":
        nombre= input("Ingrese el nombre del estudiante: ")
        plataforma.eliminar_alumno(nombre)
    elif opcion == "3":
        plataforma.mostrar_estudiantes()
    elif opcion == "4":
        print("Saliendo del programa.")
        break
    else:
        print("Opcion no válida.")
        
        