class Mascotas:
    def __init__(self, nombre, especie, edad, numero_visitas, dueño):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
        self.numero_visitas = numero_visitas
        self.dueño = dueño
        
    def __str__(self):
        return f"Mascota: {self.nombre}, Especie: {self.especie}, Edad: {self.edad}, Visitas: {self.numero_visitas}, Dueño: {self.dueño.nombre}"

class Usuario:
    def __init__(self, nombre_usuario, identificacion, numero_contacto):
        self.nombre = nombre_usuario
        self.identificacion = identificacion
        self.numero_contacto = numero_contacto
        
class Dueño(Usuario):
    def __init__(self, nombre_usuario, identificacion, numero_contacto):
        super().__init__(nombre_usuario, identificacion, numero_contacto)
        self.lista_mascotas = []
        
    def __str__(self):
        return f"Dueño: {self.nombre}, ID: {self.identificacion}, Contacto: {self.numero_contacto}, Mascotas: {[m.nombre for m in self.lista_mascotas]}"

class Veterinaria:
    def __init__(self):
        self.lista_mascotas = []
        self.lista_usuarios = []
        
    def registrar_dueño(self, nombre, identificacion, contacto):
        nuevo_dueño = Dueño(nombre, identificacion, contacto)
        self.lista_usuarios.append(nuevo_dueño)
        
    def mostrar_lista_dueños(self):
        for dueño in self.lista_usuarios:
            print(dueño)
            
    def buscar_dueño_por_nombre(self, nombre):
        for dueño in self.lista_usuarios:
            if dueño.nombre.lower() == nombre.lower():
                return dueño
        return None
    
    def registrar_mascota(self, nombre, especie, edad, numero_visitas, dueño):
        nueva_mascota = Mascotas(nombre, especie, edad, numero_visitas, dueño)
        self.lista_mascotas.append(nueva_mascota)
        dueño.lista_mascotas.append(nueva_mascota)
    
    def mostrar_mascotas(self):
        for mascota in self.lista_mascotas:
            print(mascota)
            
def pedir_datos_dueño():
    nombre = input("Ingrese su nombre completo: ").strip()
    if not all(c.isalpha() or c.isspace() for c in nombre) or nombre == "":
        print("Nombre inválido.")    
        return None
    try:
        identificacion = int(input("Ingrese su identificación: "))
        contacto = int(input("Ingrese su número de contacto: "))
    except ValueError:
        print("Identificación o contacto inválidos.")
        return None
    return nombre, identificacion, contacto

def pedir_datos_mascota(veterinaria):
    nombre_dueño = input("Ingrese el nombre del dueño: ").strip()
    dueño = veterinaria.buscar_dueño_por_nombre(nombre_dueño)
    
    if not dueño:
        print("Dueño no encontrado. Por faavor regístrelo primero.")
        return None
    nombre = input("Ingrese el nombre de su mascota: ").strip()
    especie = input("Ingrese la especie de su mascota: ").strip()
    
    try:
        edad=int(input("Ingrese la edad de su mascota: "))
    except ValueError:
        print("Edad inválida.")
        return None
    try:        
        numero_visitas = int(input("Ingrese el número de visitas de su mascota: "))
    except ValueError:
        print("Número de visitas inválido.")
        return None
    
    return nombre, especie, edad, numero_visitas, dueño



if __name__ == "__main__":
    veterinaria = Veterinaria()

    # Registrar un dueño
    datos_dueño = pedir_datos_dueño()
    if datos_dueño:
        nombre, identificacion, contacto = datos_dueño
        veterinaria.registrar_dueño(nombre, identificacion, contacto)

    print("\nLista de Dueños:")
    veterinaria.mostrar_lista_dueños()

    # Registrar una mascota
    datos_mascota = pedir_datos_mascota(veterinaria)
    if datos_mascota:
        nombre_m, especie, edad, visitas, dueño = datos_mascota
        veterinaria.registrar_mascota(nombre_m, especie, edad, visitas, dueño)

    print("\nLista de Mascotas:")
    veterinaria.mostrar_mascotas()

    print("\nLista de Dueños actualizada:")
    veterinaria.mostrar_lista_dueños()