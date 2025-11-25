"""
Nombres: Jhan Carlos Piandoy Jurado
         Ever Manuel Castillo Casanova

"""

class Usuario:
    def __init__(self, codigo, nombre, programa, tipo):
        self.codigo = codigo
        self.nombre = nombre
        self.programa = programa
        self.tipo = tipo
        self.prestamos = []

    def __str__(self):
        if self.tipo == 1:
            tipo_str = "Estudiante"
        else:
            tipo_str = "Docente"
        return f"Código: {self.codigo}, Nombre: {self.nombre}, Programa: {self.programa}, Tipo: {tipo_str}"


class Recurso:
    def __init__(self, codigo, nombre):
        self.codigo = codigo
        self.nombre = nombre
        self.disponible = True

    def __str__(self):
        if self.disponible:
            estado = "Disponible"
        else:
            estado = "Prestado"
        return f"Código: {self.codigo}, Nombre: {self.nombre}, Estado: {estado}"


class Prestamo:
    def __init__(self, usuario, recurso):
        self.usuario = usuario
        self.recurso = recurso

    def __str__(self):
        return f"Usuario: {self.usuario.nombre} ({self.usuario.codigo}), Recurso: {self.recurso.nombre} ({self.recurso.codigo})"


class CentralPrestamos:
    def __init__(self):
        self.lista_usuarios = []
        self.lista_recursos = []
        self.lista_prestamos = []

    def adicionar_usuario(self, usuario):
        self.lista_usuarios.append(usuario)
        print(f"Usuario '{usuario.nombre}' agregado correctamente.")

    def consultar_usuario(self, codigo):
        for u in self.lista_usuarios:
            if u.codigo == codigo:
                return u
        return None

    def adicionar_recurso(self, recurso):
        self.lista_recursos.append(recurso)
        print(f"Recurso '{recurso.nombre}' agregado correctamente.")

    def consultar_recurso(self, codigo):
        for r in self.lista_recursos:
            if r.codigo == codigo:
                return r
        return None


    def realizar_prestamo(self, codigo_usuario, codigo_recurso):
        usuario = self.consultar_usuario(codigo_usuario)
        recurso = self.consultar_recurso(codigo_recurso)

        if not usuario:
            print("El usuario no esta registrado.")
            return
        if not recurso:
            print("El recurso no existe.")
            return
        if not recurso.disponible:
            print("El recurso ya está prestado.")
            return


        if usuario.tipo == 2:
            prestamos_actuales = len(usuario.prestamos)
            limite_prestamos = 3

            if prestamos_actuales >= limite_prestamos:
                print("El docente ya tiene el máximo permitido de 3 prestamos.")
                return

        prestamo = Prestamo(usuario, recurso)
        self.lista_prestamos.append(prestamo)
        usuario.prestamos.append(prestamo)
        recurso.disponible = False
        print(f"Préstamo realizado: {usuario.nombre}:{recurso.nombre}")

    def realizar_devolucion(self, codigo_recurso):
        for p in self.lista_prestamos:
            if p.recurso.codigo == codigo_recurso:
                p.recurso.disponible = True
                p.usuario.prestamos.remove(p)
                self.lista_prestamos.remove(p)
                print(f"Recurso {p.recurso.nombre} devuelto .")
                return
        print("No se encontro préstamo para ese recurso.")

    def consultar_prestamos_usuario(self, codigo_usuario):
        usuario = self.consultar_usuario(codigo_usuario)
        if not usuario:
            print("Usuario no encontrado.")
            return
        print(f"\nPrestamos de {usuario.nombre}:")
        for p in usuario.prestamos:
            print(p)
        print()


    def estado_recurso(self, codigo_recurso):
        recurso = self.consultar_recurso(codigo_recurso)
        if recurso:
            print(f"Estado del recurso:{recurso}")
        else:
            print("Recurso no encontrado.")




def pedir_datos_usuario():
    codigo = int(input("Ingrese codigo del usuario: "))
    nombre = input("Ingrese nombre del usuario: ")
    programa = input("Ingrese programa: ")
    tipo = int(input("Ingrese tipo de usuario (1:Estudiante, 2:Docente): "))
    return codigo, nombre, programa, tipo


def pedir_datos_recurso():
    codigo = int(input("Ingrese codigo del recurso: "))
    nombre = input("Ingrese nombre del recurso: ")
    return codigo, nombre




def menu_usuarios(central):
    while True:
        print("\n MANEJO DE USUARIOS ")
        print("1. Adicionar usuario")
        print("2. Consultar usuario")
        print("3. Volver al menú principal")

        op = input("Seleccione una opción: ")
        if op == "1":
            datos = pedir_datos_usuario()
            u = Usuario(*datos)
            central.adicionar_usuario(u)
        elif op == "2":
            cod = int(input("Ingrese codigo del usuario: "))
            u = central.consultar_usuario(cod)
            if u:
                print(u)
            else:
                print("Usuario no encontrado.")
        elif op == "3":
            break
        else:
            print("Opción invalida.")


def menu_recursos(central):
    while True:
        print("\n MANEJO DE RECURSOS")
        print("1. Adicionar recurso")
        print("2. Consultar recurso")
        print("3. Volver al menú principal")

        op = input("Seleccione una opcion: ")
        if op == "1":
            datos = pedir_datos_recurso()
            r = Recurso(*datos)
            central.adicionar_recurso(r)
        elif op == "2":
            cod = int(input("Ingrese código del recurso: "))
            r = central.consultar_recurso(cod)
            if r:
                print(r)
            else:
                print("Recurso no encontrado.")
        elif op == "3":
            break
        else:
            print("Opción invalida.")


def menu_prestamos(central):
    while True:
        print("\n MANEJO DE PRÉSTAMOS")
        print("1. Realizar prestamo")
        print("2. Realizar devolucion")
        print("3. Consultar prestamos por usuario")
        print("4. Volver al menu principal")

        op = input("Seleccione una opcion: ")
        if op == "1":
            cu = int(input("Codigo del usuario: "))
            cr = int(input("Codigo del recurso: "))
            central.realizar_prestamo(cu, cr)
        elif op == "2":
            cr = int(input("Codigo del recurso a devolver: "))
            central.realizar_devolucion(cr)
        elif op == "3":
            cu = int(input("Codigo del usuario: "))
            central.consultar_prestamos_usuario(cu)
        elif op == "4":
            break
        else:
            print("Opción inválida.")


def menu_estadisticas(central):
    while True:
        print("\n ESTADÍSTICAS ")
        print("1. Estado de un recurso")
        print("2. Volver al menu principal")

        op = input("Seleccione una opcion: ")
        if op == "1":
            cr = int(input("Codigo del recurso: "))
            central.estado_recurso(cr)
        elif op == "2":
            break
        else:
            print("Opción invalida.")



def menu_principal():
    central = CentralPrestamos()
    while True:
        print("\n CENTRAL DE PRESTAMOS UDENAR")
        print("1. Manejo de usuarios")
        print("2. Manejo de recursos")
        print("3. Manejo de préstamos y devoluciones")
        print("4. Estadisticas")
        print("5. Salir")
 

        op = input("Seleccione una opcion: ")
        if op == "1":
            menu_usuarios(central)
        elif op == "2":
            menu_recursos(central)
        elif op == "3":
            menu_prestamos(central)
        elif op == "4":
            menu_estadisticas(central)
        elif op == "5":
            break
        else:
            print("Opción invalida.")




if __name__ == "__main__":
    menu_principal()
