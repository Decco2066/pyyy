class Persona:
    def __init__(self,nombre,edad,nacionalidad):
        self.nombre=nombre
        self.edad=edad
        self.nacionalidad=nacionalidad
    def hablar(self):
        print("Estoy hablando.")
        
class Artista:
    def __init__(self,habilidad):
        self.habilidad=habilidad
    def mostrar_habilidad(self):
        return f"Mi habilidad es {self.habilidad}"



class EmpleadoArtista(Persona,Artista):
    def __init__(self, nombre, edad, nacionalidad,habilidad,empresa,salario):
        Persona.__init__(self,nombre, edad, nacionalidad)
        Artista.__init__(self,habilidad)
        self.salario=salario
        self.empresa=empresa
        
    
        
    def presentarse(self):
        print(f"Hola, soy {self.nombre}. {self.mostrar_habilidad()} y trabajo en {self.empresa}.")

        
roberto=EmpleadoArtista("Jhon",43,"Colombia","Cantar","Programador",1000)

roberto.presentarse()