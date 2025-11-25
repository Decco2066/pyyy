class Producto:
    def __init__(self, id, tipo_producto, valor_unitario, cantidad_bodega, cantidad_minima):
        self.id = id
        self.tipo_producto = tipo_producto
        self.valor_unitario = valor_unitario
        self.cantidad_bodega = cantidad_bodega
        self.cantidad_minima = cantidad_minima

    def __str__(self):
        return (f"ID: {self.id}, Tipo: {self.tipo_producto}, "
                f"Valor Unitario: ${self.valor_unitario}, "
                f"Bodega: {self.cantidad_bodega}, "
                f"Mínimo: {self.cantidad_minima}")


class Tienda:
    def __init__(self, nombre="Sin nombre"):
        self.nombre = nombre
        self.lista_productos = []

    def adicionar_producto(self, producto):
        self.lista_productos.append(producto)
        print(f"✅ Producto '{producto.tipo_producto}' agregado correctamente.\n")

    def mostrar_productos(self):
        if not self.lista_productos:
            print("⚠️ No hay productos registrados.\n")
        else:
            print(f"\n📦 Productos en {self.nombre}:")
            for producto in self.lista_productos:
                print(producto)
            print()

    def consultar_producto(self, id_producto):
        for producto in self.lista_productos:
            if producto.id == id_producto:
                return producto
        return None


def pedir_datosPro():
    
def buscarProd():    


# ---------------- MENU PRINCIPAL ----------------
def mostrar_menu():
    print("========== MENÚ TIENDA ==========")
    print("1. Adicionar producto")
    print("2. Mostrar productos")
    print("3. Consultar producto por ID")
    print("4. Salir")
    print("=================================")


if __name__ == "__main__":
    tienda = Tienda("Tienda Don Jhax")

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            try:
                id = int(input("Ingrese ID del producto: "))
                tipo = input("Ingrese tipo de producto: ").strip()
                valor = int(input("Ingrese valor unitario: "))
                cantidad_bodega = int(input("Ingrese cantidad en bodega: "))
                cantidad_minima = int(input("Ingrese cantidad mínima: "))
            except ValueError:
                print("❌ Error: ingrese valores numéricos válidos.\n")
                continue

            producto = Producto(id, tipo, valor, cantidad_bodega, cantidad_minima)
            tienda.adicionar_producto(producto)

        elif opcion == "2":
            tienda.mostrar_productos()

        elif opcion == "3":
            try:
                id_buscar = int(input("Ingrese el ID del producto a consultar: "))
            except ValueError:
                print("❌ Error: el ID debe ser un número.\n")
                continue

            producto = tienda.consultar_producto(id_buscar)
            if producto:
                print("\n✅ Producto encontrado:")
                print(producto, "\n")
            else:
                print("⚠️ No se encontró ningún producto con ese ID.\n")

        elif opcion == "4":
            print("👋 ¡Gracias por usar la Tienda Don Jhax!")
            break

        else:
            print("❌ Opción inválida. Intente de nuevo.\n")