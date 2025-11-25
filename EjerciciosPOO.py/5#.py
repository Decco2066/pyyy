""" Programa veterinaria """

class Mascotas():
    def __init__(self, nombre, especie, edad, numero_visitas ):
        super().__init__()
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
        self.numero_visitas = numero_visitas

class Usuario:
    def __init__(self, nombre_usuario, identificacion, numero_contacto):
        self.nombre = nombre_usuario
        self.identificacion = identificacion
        self.numero_contacto = numero_contacto


class Dueño(Usuario):
    def __init__(self, nombre_usuario, identificacion, numero_contacto, lista_mascotas):
        super().__init__(nombre_usuario, identificacion, numero_contacto)
        self.lista_mascotas = lista_mascotas
        

class Veterinaria:
    def __init__(self):
        self.lista_mascotas = []
        self.lista_usuarios = []
             
    def registrar_dueño(self):
        while True:
            nombre_usuario = input("Ingrese su nombre: ")
            identificacion = int(input("Ingrese su identificacion: "))
            numero_contacto = int(input("Ingrese su numero de contacto: "))
            dict_dueño={
                "Nombre": nombre_usuario,
                "Identificacion": identificacion,
                "Numero de contacto": numero_contacto           
            }
            self.lista_usuarios.append(dict_dueño)
        
                
            
            break        
             
    def mostrar_lista_dueños(self):
        for i in self.lista_usuarios:
            print(i)
                 


             
    def registrar_mascotas(self):
        """Codigo para registrar mascotas y guardarlo en el diccionario"""
        
        nombre_dueño=input("Ingrese el nombre del dueño de la mascota: ")
        dueño_encontrado=False
        for usuario in self.lista_usuarios:
            if usuario["Nombre"]==nombre_dueño:
                dueño_encontrado=True
                break
                
        if not dueño_encontrado:
            print("Ese dueño no está registrado. Por favor, regístrelo primero.")
                
        while True:
            nombre=input("Ingrese el nombre de su mascota: ")
            especie=input("Ingrese la especie a la cual pertenece su mascota: ")
            edad = int(input("Ingrese la edad de su mascota: "))
            numero_visitas = int(input("Ingrese el numero de visitas de su mascota: "))




            dict_mascotas={
                "Nombre": nombre,
                "Especie": especie,
                "Edad": edad,
                "Nuero de visitas": numero_visitas,
                "Dueño": nombre_dueño
            }
            
            self.lista_mascotas.append(dict_mascotas)
            for mascota in self.lista_usuarios:
                mascota["Mascota"]=nombre
                
               

            continuar=input("¿Desea registrar mas mascotas? s/n")
            if continuar != "s":
                break
    def mostrar_mascotas(self):
        for i in self.lista_mascotas:
            print(i)
            

        
        
        

            
        
class Administrador(Usuario):
    """Espacio para implementar la clase Administrador"""


veterinaria=Veterinaria()        
"""veterinaria.registrar_mascotas()
veterinaria.mostrar_mascotas()"""
veterinaria.registrar_dueño()
veterinaria.mostrar_lista_dueños()
veterinaria.registrar_mascotas()
veterinaria.mostrar_mascotas()
veterinaria.mostrar_lista_dueños()
veterinaria.mostrar_mascotas()
