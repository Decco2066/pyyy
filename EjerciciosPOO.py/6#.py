class Mascotas:
    def __init__(self, nombre, especie, edad, numero_visitas, dueño):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
        self.numero_visitas = numero_visitas
        self.dueño = dueño
        self.historial_visitas = []
    
    def __str__(self):
        return f"Mascota: {self.nombre}, Especie: {self.especie}, Edad: {self.edad}, Visitas: {self.numero_visitas}, Dueño: {self.dueño.nombre}"

class Usuario:
    def __init__(self, nombre_usuario, identificacion, numero_contacto):
        self.nombre = nombre_usuario
        self.identificacion = identificacion
        self.numero_contacto = numero_contacto
        
class Dueño(Usuario):
    def __init__(self, nombre_usuario, identificacion, numero_contacto,):
        super().__init__(nombre_usuario, identificacion, numero_contacto)
        self.lista_mascotas=[]
        
    def __str__(self):
        return f"Dueño: {self.nombre}, ID: {self.identificacion}, Contacto: {self.numero_contacto}, Mascota: {self.mascota}"

class Visita():
    def __init__(self, fecha, motivo):
        self.fecha=fecha
        self.motivo=motivo
    
    def __str__(self):
        return f"{self.fecha} - motivo: {self.motivo}"    

    
class Veterinaria:
    def __init__(self):
        self.lista_mascotas = []
        self.lista_usuarios = []
        
    def registrar_dueño(self, nombre, identificacion, contacto):
        nuevo_dueño = Dueño(nombre, identificacion, contacto)
        self.lista_usuarios.append(nuevo_dueño)
    
    def pedir_datos_dueño():
        nombre_usuario = input("Ingrese su nombre completo: ").strip()
        if not all(caracter.isalpha() or caracter.isspace() for caracter in nombre_usuario) or nombre_usuario == "":
            print("Entrada inválida.")
            return None

        try:
            identificacion = int(input("Ingrese su identificación: "))
            numero_contacto = int(input("Ingrese su número de contacto: "))
        except ValueError:
            print("Identificación o contacto no válidos.")
            return None

        return nombre_usuario, identificacion, numero_contacto
        
    
        

                
        mascota= input("Ingrese el nombre de su mascota: ")
        
        nuevo_dueño = Dueño(nombre_usuario,identificacion,numero_contacto,mascota)
        self.lista_usuarios.append(nuevo_dueño)
        print("Dueño registrado.")

    def mostrar_lista_dueños(self):
        for dueño in self.lista_usuarios:
            print(dueño)
            
    def buscar_dueño_por_nombre(self, nombre):
        for dueño in self.lista_usuarios:
            if dueño.nombre == nombre:
                return dueño
        return None
    
    def registrar_mascotas(self):
        nombre_dueño = input("Ingrese el nombre del dueño de la mascota: ")
        dueño = self.buscar_dueño_por_nombre(nombre_dueño)

        if not dueño:
            print("Dueño no encontrado. Por favor regístrelo primero.")
            return       
                
        nombre = input("Ingrese el nombre de su mascota: ")
              
        especie = input("Ingrese la especie a la cual pertenece su mascota: ")
        edad = int(input("Ingrese la edad de su mascota: "))
        numero_visitas = int(input("Ingrese el número de visitas de su mascota: "))

        nueva_mascota = Mascotas(nombre, especie, edad, numero_visitas, dueño)
        self.lista_mascotas.append(nueva_mascota)
        dueño.lista_mascotas.append(nueva_mascota)

        print("Mascota registrada con éxito.")

    def mostrar_mascotas(self):
        for mascota in self.lista_mascotas:
            print(mascota)


veterinaria=Veterinaria()
veterinaria.registrar_dueño()
veterinaria.mostrar_lista_dueños()
veterinaria.registrar_mascotas()
veterinaria.mostrar_mascotas()
veterinaria.mostrar_lista_dueños()
visita = Visita("2025-07-24", "Vacunación")
Mascotas.agregar_visita(visita)