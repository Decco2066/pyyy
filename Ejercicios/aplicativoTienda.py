import os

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
        prod2 = Producto("gorra", 1, 3000, 50, 5)
        prod3 = Producto("cuaderno", 1, 5000, 50, 5)
        self.adicionarProductos(prod)
        self.adicionarProductos(prod2)
        self.adicionarProductos(prod3)

    def adicionarProductos(self, producto):
            self.productos.append(producto)
            print(f"Producto '{producto.id}' agregado a la tienda.")
    
    def consultarProducto(self, nombre):
        for prod in self.productos:
            if prod.id == nombre:
                return prod
            
    def adicionarProductoTeclado(self):
        id = input("Ingrese ID del producto: ")
        tipo = leerEntero("Ingrese tipo de producto (1-5): ")
        valorUnitario = leerEntero("Ingrese valor unitario: ")
        cantidadBodega = leerEntero("Ingrese cantidad en bodega: ")
        cantidadMinima = leerEntero("Ingrese cantidad minima: ")
        prod = Producto(id, tipo, valorUnitario, cantidadBodega, cantidadMinima)
        self.adicionarProductos(prod)
    
            
            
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
            if prodactual !=None:
                print(prodactual)
                # capturar cantidad y validar
                cantidad = leerEntero("cantidad: ")
                if prodactual.cantidadBodega > cantidad:
                    cantidadv = cantidad
                elif prodactual.cantidadBodega > 0:
                    cantidadv = producto.cantidadBodega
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
                Tienda.NoFactura += 1
                self.dineroenCaja += factura.valorFactura
                break




#--------------------------------------------------------------------------------------------------------------------------#

class Producto:
    def __init__(self, id, tip, vunit, cantBod, cantMin):
        self.id = id
        self.tipoProducto = tip
        self.valorUnitario = vunit
        self.cantidadBodega = cantBod
        self.cantidadMinima = cantMin

    
    def __str__(self):
        return f"{self.id}, valor = {self.valorUnitario}, cant = {self.cantidadBodega},"
#--------------------------------------------------------------------------------------------------------------------------#
class Venta:
    def __init__(self, prod, cant):
        self.producto = prod
        self.cantidad = cant
    def __str__(self):
        return f"{self.producto.id}, {self.cantidad}"
    
#--------------------------------------------------------------------------------------------------------------------------#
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

    def mostrarFacturasResumen(self):
        print(f"NoFactura {self.noFacturas}, valor = {self.valorFactura}")
        for venta in self.ventas:
            print(venta)

    def mostrarFacturasconDetalle(self):
        print(f"NoFactura {self.noFacturas}")
        print("---------------------")
        for venta in self.ventas:
            print(venta)

        print("----------------------")
        print(f"Totalventa = {self.valorFactura}")

    def mostrarVentaPorProducto(self, idprod):
        for venta in self.ventas:
            if venta.producto.id == idprod:
                print(venta)
#--------------------------------------------------------------------------------------------------------------------------#


def leerEntero(cadena):
    while True:
        try:
            dato = int(input(cadena))
            return dato
        except ValueError:
            print("Error, dato invalido")

#--------------------------------------------------------------------------------------------------------------------------#
def manejoVentas(tienda):
    while True:
        print("\nManejo Ventas")
        print("-----------------------")
        print("1. Realizar ventas")
        print("2. Mostrar Facturas Resumen")
        print("3. Mostrar Facturas Detalle")
        print("4. Mostrar Facturas con Detalle")
        print("6. Almacenar Productos en Archivo")
        print("0. Regresar al menú principal")
        opcion = leerEntero("Opción: ")

        if opcion == 1:
            tienda.realizarVenta()
        elif opcion == 2:
            if len(tienda.facturas) == 0:
                print("No hay facturas registradas.")

            else:
                for factura in tienda.facturas:
                    factura.mostrarFacturaDetalle()

        elif opcion == 3:
            if len(tienda.facturas) == 0:
                print("No hay facturas registradas.")
            else:
                for factura in tienda.facturas:
                    factura.mostrarFacturasResumen()
        elif opcion == 4:
            if len(tienda.facturas) == 0:
                print("No hay facturas registradas.")
            else:
                for factura in tienda.facturas:
                    factura.mostrarFacturasconDetalle()
        elif opcion == 5:
            idprod = input("Ingrese el ID del producto: ")
            for factura in tienda.facturas:
                factura.mostrarVentaPorProducto(idprod)

        elif opcion == 6:
            almacenarProductosEnArchivo(tienda)


        elif opcion == 0:
            break
        else:
            print("Opción inválida.")



#--------------------------------------------------------------------------------------------------------------------------#

def manejoPedidos(tienda):
    while True:
        print("\nManejo Pedidos")
        print("-----------------------")
        print("1. Realizar Pedido")
        print("2. Mostrar Pedidos")
        print("0. Regresar al menú principal")
        opcion = leerEntero("Opción: ")

        if opcion == 1:
            print("Realizar Pedido - Funcionalidad no implementada aún.")
        elif opcion == 2:
            print("Mostrar Pedidos - Funcionalidad no implementada aún.")
        elif opcion == 0:
            break
        else:
            print("Opción inválida.")
        






#Programa Principal





"""    adicionarProductosDeArchivo()
    mostrarProductos()
"""
def crearTienda():
    tienda = Tienda([],[])
    tienda.adicionarProductoTienda()

    tienda.adicionarProductoTeclado()
    return tienda



def almacenarProductosEnArchivo(tienda):
    of= open("productos.dat","w")
    for prod in tienda.productos:
        reg=prod.id+" "+str(prod.tipoProducto)+" "+str(prod.valorUnitario)+" "+str(prod.cantidadBodega)+" "+str(prod.cantidadMinima)+"\n"
        of.write(reg)
    of.close()
    print("Productos almacenados en archivo productos.dat")  





if not os.path.exists("productos.dat"):
    tienda = crearTienda()
    tienda.adicionarProductoTienda()
    tienda.mostrarProductos()
    almacenarProductosEnArchivo(tienda)

else:
    tienda = crearTienda()
manejoVentas(tienda)
