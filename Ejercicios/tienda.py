class Tienda:
    dineroenCaja=0
    NoFactura = 0

    def __init__(self, productos, fechas):
        self.productos = productos
        self.fechas = fechas
        self.facturas = []

    def mostrarProductos(self):
        if len(self.productos)> 0:
            for prod in self.productos:
                print(prod)
        else:
            print("No hay productos en la tienda")

    def adicionarProductoTienda(self):
        prod = Producto("lapiz", 1, 2000, 50, 5)
        self.adicionarProductos(prod)

    def adicionarProductos(self, producto):
            self.productos.append(producto)
            print(f"Producto '{producto.id}' agregado a la tienda.")
    
    def consultarProducto(self, nombre):
        nombre = nombre.strip().lower()
        for prod in self.productos:
            if prod.id.lower() == nombre:
                return prod
        return None  

    def realizarVenta(self):
        #obtener Numero de factura
        numeroFactura = Tienda.NoFactura + 1
        #crear objeto Factura
        factura = Factura(numeroFactura)
        #realizar ciclo para las ventas
        while True:
            self.mostrarProductos()
            #capturar Producto
            producto = input("Seleccionar Producto")
            #consultar producto
            prodactual = self.consultarProducto(producto)
            if prodactual is None:
                
                print("Producto no encontrado. Intente de nuevo.")
                continue
            if prodactual !=None:
                print(prodactual)
                # capturar cantidad y validar
                cantidad = leerEntero("cantidad: ")
                if prodactual.cantidadBodega > cantidad:
                    cantidadv = cantidad
                elif prodactual.cantidadBodega > 0:
                    cantidadv = prodactual.cantidadBodega
                else:
                    print("No hay productos en venta")
                    continue
            valorventa = prodactual.valorUnitario * cantidadv
            print(f"producto{prodactual.id}, cantidad{cantidadv}, valor venta{valorventa}")

            venta = Venta(prodactual, cantidadv)
            factura.ventas.append(venta)
            factura.valorFactura += valorventa
            prodactual.cantidadBodega -= cantidadv
            resp =input("Desea agregar mas productos? s/n")
            if resp == "N" or resp == "n":
                #adicionar factura a factura
                self.facturas.append(factura)
                factura.mostrarFacturaDetalle()
                break





class Producto:
    def __init__(self, id, tip, vunit, cantBod, cantMin):
        self.id = id
        self.tipoProducto = tip
        self.valorUnitario = vunit
        self.cantidadBodega = cantBod
        self.cantidadMinima = cantMin

    
    def __str__(self):
        return f"{self.id}, valor = {self.valorUnitario}, cant = {self.cantidadBodega},"
    
class Venta:
    def __init__(self, prod, cant):
        self.producto = prod
        self.cantidad = cant
    def __str__(self):
        return f"{self.producto.id}, {self.cantidad}"
    

class Factura:
    def __init__(self, noFact):
        self.noFacturas = noFact
        self.valorFactura = 0
        self.ventas = []
    
    def mostrarFacturaDetalle(self):
        print(f"NoFactura {self.noFacturas}")
        print("---------------------")
        for venta in self.ventas:
            print(venta)

        print("----------------------")
        print(f"Totalventa = {self.valorFactura}")

def leerEntero(cadena):
    while True:
        try:
            dato = int(input(cadena))
            return dato
        except ValueError:
            print("Error, dato invalido")


def manejoVentas(tienda):
    while True:
        print("\nManejo Ventas")
        print("-----------------------")
        print("1. Realizar ventas")
        print("2. Mostrar Facturas Detalle")
        print("3. Regresar al menú principal")
        opcion = leerEntero("Opción: ")

        if opcion == 1:
            tienda.realizarVenta()
        elif opcion == 2:
            if len(tienda.facturas) == 0:
                print("No hay facturas registradas.")
            else:
                Factura.mostrarFacturaDetalle()
        elif opcion == 3:
            break
        else:
            print("Opción inválida.")




        






#Programa Principal


def crearTienda():
    tienda = Tienda([],[])
    tienda.adicionarProductoTienda()
    return tienda

tienda = crearTienda()

producto1 = Producto("gorra", 1, 2000, 50, 5)
tienda.adicionarProductos(producto1)

manejoVentas(tienda)