class Mascotas:
    def __init__(self, nombre, especie, edad, numero_visitas, dueño):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
        self.numero_visitas = numero_visitas
        self.dueño = dueño  # Referencia directa a una instancia de Dueño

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
        return f"Dueño: {self.nombre}, ID: {self.identificacion}, Contacto: {self.numero_contacto}"


class Veterinaria:
    def __init__(self):
        self.lista_mascotas = []
        self.lista_usuarios = []

    def registrar_dueño(self):
        nombre_usuario = input("Ingrese su nombre: ")
        identificacion = int(input("Ingrese su identificación: "))
        numero_contacto = int(input("Ingrese su número de contacto: "))
        
        nuevo_dueño = Dueño(nombre_usuario, identificacion, numero_contacto)
        self.lista_usuarios.append(nuevo_dueño)
        print("Dueño registrado con éxito.")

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