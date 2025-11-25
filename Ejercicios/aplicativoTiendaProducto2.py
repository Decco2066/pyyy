import os
import pickle
def leerInt(cadena):
    while True:
        try:
            dato=int(input(cadena))
            return dato
        except ValueError:
            print('Error de sintaxis: Digitar valor entero')

def leerFloat(cadena):
    while True:
        try:
            dato=float(input(cadena))
            return dato
        except ValueError:
            print('Error de sintaxis: Digitar valor real')

def leerCadena(cadena):
    dato=input(cadena)
    return dato

class Producto:
    #Superclase padre

    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def mostrar_info(self):
        return f"Nombre: {self.nombre}, Precio: {self.precio:.2f}"

    def calcular_impuesto(self, tasa_impuesto):
        return self.precio * tasa_impuesto

class Papeleria(Producto):
    # subclase papeleria con su constructor
    def __init__(self, nombre, precio, tipo):
        super().__init__(nombre, precio)
        self.tipo = tipo

    #redefine el metodo mostrar_info de acuerdo a su características
    def mostrar_info(self):
        return f"Papelería - Nombre: {self.nombre}, Precio: {self.precio:.2f}, Tipo: {self.tipo}"
    
    #redefine el método calcular_impuesto de acuerdo a sus características
    def calcular_impuesto(self, tasa_impuesto):
        # Aplica un descuento del 10% en el impuesto para productos de papelería
        return super().calcular_impuesto(tasa_impuesto) * 0.90

class Drogueria(Producto):
    def __init__(self, nombre, precio, fechaVencimiento):
        super().__init__(nombre, precio)
        self.fechaVencimiento = fechaVencimiento

    #redefine el metodo mostrar_info de acuerdo a su características
    def mostrar_info(self):
        return f"Droguería - Nombre: {self.nombre}, Precio: {self.precio:.2f}, Fecha de Vencimiento: {self.fechaVencimiento}"
    
    #redefine el método calcular_impuesto de acuerdo a sus características
    def calcular_impuesto(self, tasa_impuesto):
        # Aplica un 5% extra en el impuesto para productos de droguería
        return super().calcular_impuesto(tasa_impuesto) * 1.05

class Mercado(Producto):
    def __init__(self, nombre, precio, peso):
        super().__init__(nombre, precio)
        self.peso = peso

    #redefine el metodo mostrar_info de acuerdo a su características
    def mostrar_info(self):
        return f"Mercado - {super().mostrar_info()}, Peso: {self.peso}g"
    
    #redefine el método calcular_impuesto de acuerdo a sus características
    def calcular_impuesto(self, tasa_impuesto):
        # Aplica tasa estándar para productos de mercado
        return super().calcular_impuesto(tasa_impuesto)

class ExceptionProductoYaExiste(Exception):
    #define una excepcion para controlar que el producto ya existe 
    pass

class Tienda:
    # definición de una clase tienda que va a contener varios productos
    impuesto=0.18
    def __init__(self,productos):
        self.productos=productos
    
    def adicionarProducto(self,producto):
        self.productos.append(producto)
    
    
    #lanza la excepcion prroductoYaExiste 
    def validarProducto(self,nombre):
        for prod in self.productos:
            if prod.nombre==nombre:
                #
                raise ExceptionProductoYaExiste('Producto ya existe')
    
    def mostrarProductos(self):
        for prod in self.productos:
            print(prod.mostrar_info())

    def calcularImpuestoProductos(self):
        for prod in self.productos:
            impuesto=prod.calcular_impuesto(Tienda.impuesto)
            print(prod.mostrar_info(),' impuesto ->',impuesto)

    def buscarProducto(self,nombre):
        for prod in self.productos:
            if prod.nombre==nombre:
                return prod
        return None

    def calcularPrecioProductos(self):
        for prod in self.productos:
            impuesto=prod.calcular_impuesto(Tienda.impuesto)
            precio=prod.precio+impuesto
            print(prod.mostrar_info(),' impuesto ->',impuesto, '  Precio -> ', precio)

def adicionarProductoPapeleria(tienda):
    try:
        nombre=leerCadena('Digitar nombre ->')
        tienda.validarProducto(nombre)
        precio=leerFloat('Digitar valor ->')
        tipo=leerCadena('Digitar tipo producto ->')
        producto=Papeleria(nombre,precio,tipo)
        tienda.adicionarProducto(producto)

    except ExceptionProductoYaExiste:
        print(f'producto {nombre} ya existe')

def adicionarProductoDrogueria(tienda):
    try:
        nombre=leerCadena('Digitar nombre ->')
        tienda.validarProducto(nombre)
        precio=leerFloat('Digitar valor ->')
        fechaVen=leerCadena('Digitar tipo fecha vencimiento ''aaaa-mm-dd''producto ->')
        producto=Drogueria(nombre,precio,fechaVen)
        tienda.adicionarProducto(producto)
    except ExceptionProductoYaExiste:
        print(f'producto {nombre} ya existe')

def adicionarProductoMercado(tienda):
    try:
        nombre=leerCadena('Digitar nombre ->')
        tienda.validarProducto(nombre)
        precio=leerFloat('Digitar valor ->')
        unidamed=leerCadena('Digitar Unidad de medida ->')
        producto=Mercado(nombre,precio,unidamed)
        tienda.adicionarProducto(producto)

    except ExceptionProductoYaExiste:
        print(f'producto {nombre} ya existe')

def calcularImpuestoProducto(tienda):
    tienda.mostrarProductos()
    prod=leerCadena('DeterminarProducto ->')
    producto= tienda.buscarProducto(prod)
    if producto!=None:
        impuesto=producto.calcular_impuesto(Tienda.impuesto)
        print(producto.mostrar_info(),'impuesto ->',impuesto)
    else:
        print('producto no existe')
    
def calcularImpuestoProductos(tienda):
    tienda.calcularImpuestoProductos()
    
def calcularPrecioProducto(tienda):
    tienda.mostrarProductos()
    prod=leerCadena('DeterminarProducto ->')
    producto= tienda.buscarProducto(prod)
    if producto!=None:
        impuesto=producto.calcular_impuesto(Tienda.impuesto)
        precio=producto.precio+impuesto
        print(producto.mostrar_info(),'impuesto ->',impuesto,' Precio Final ',precio)
    else:
        print('producto no existe')
    

def calcularPrecioProductos(tienda):
    tienda.calcularPrecioProductos()

def cargarProductosArchivo(tienda):
    try:
        archprod=open('productosh.txt','w')
        for prod in tienda.productos:
            if isinstance(prod,Papeleria):
                #arma registro para papeleria
                reg='Papeleria '+prod.nombre+' '+str(prod.precio)+' '+prod.tipo+'\n'
            elif isinstance(prod,Drogueria):
                #arma registro para Droguería
                reg='Drogueria '+ prod.nombre+' '+str(prod.precio)+' '+prod.fechaVencimiento+'\n'
            else:
                #arma registro para mercado
                reg='Mercado '+prod.nombre+' '+str(prod.precio)+' '+str(prod.peso)+'\n'
            #escribe la informacion en el archivo abierto
            archprod.write(reg)
        print('se creo archivo de productos ')
        os.system('pause')
    except FileNotFoundError:
        print('Archivo no encontrado')    
    finally:
        archprod.close()

def cargarProductosDeArchivo():
    try:
        productos=[]
        archprod=open('productosh.txt')
        #lee registro por registro y lo llama line
        for line in archprod:
            #limpia los caracteres especiales con strip() y forma una lista de string con split()
            #el indice 0 correponde al nombre del objeto los demás a los datos
            regprod=line.strip().split()
            #los indices 1 y 2 son comunes 
            nombre=regprod[1]
            precio=float(regprod[2])
            #el del índice 3 hace la diferencia y determina el tipo de objeto que va a la lista
            if regprod[0]=='Papeleria':
                tipo=regprod[3]
                productos.append(Papeleria(nombre,precio,tipo))
            elif regprod[0]=='Drogueria':
                fecha=regprod[3]
                productos.append(Drogueria(nombre,precio,fecha))

            else:
                peso=int(regprod[3])
                productos.append(Mercado(nombre,precio,peso))
        return productos

    except FileNotFoundError:
        print('archivo no se pudo abrir ')

    finally:
        archprod.close()

def calcularValores(tienda):
    impuesto=Tienda.impuesto
    while True:
        print ('Menu Ejercicios')
        print('------------------------------')
        print('1. Calcular impuesto producto ')
        print('2. Calcular impuesto todos los productos ')
        print('3. Calcular precio final producto ')
        print('4. Calcular precio final todos los productos ')
        
        print('5. Salir ')
        print('------------------------------ ')
        
        
        opcion=leerInt('Opcion --> ')
        match opcion:
            case 1:
                calcularImpuestoProducto(tienda)
                os.system('pause')
                
            case 2:
                calcularImpuestoProductos(tienda)
                os.system('pause')
            
            case 3:
                calcularPrecioProducto(tienda)
                os.system('pause')
            case 4:
                calcularPrecioProductos(tienda)
                os.system('pause')
            
            case 5:
                
                break
            case other:
                print('error opcion invalida ')

def adicionarProductosTienda(tienda):
    while True:
        print ('Menu Ejercicios')
        print('------------------------------')
        print('1. Adicionar Papeleria ')
        print('2. Adicionar Droguería ')
        print('3. Adicionar Mercado ')
        print('4. Mostrar productos')
        print('5. Salir ')
        print('------------------------------ ')
        
        
        opcion=leerInt('Opcion --> ')
        match opcion:
            case 1:
                adicionarProductoPapeleria(tienda)
                os.system('pause')
                                
            case 2:
                adicionarProductoDrogueria(tienda)
                os.system('pause')
            
            case 3:
                adicionarProductoMercado(tienda)
                os.system('pause')
            
            case 4:
                tienda.mostrarProductos()
                os.system('pause')

            
            case 5:
                
                break
            case other:
                print('error opcion invalida ')

def main():
    sw=False
    while True:
        print ('Menu Ejercicios')
        print('------------------------------')
        print('1. Crear Tienda ')
        print('2. Adicionar Producto ')
        print('3. Mostrar productos ')
        print('4. Calcular precios ')
        print('5. Salir ')
        print('------------------------------ ')
        
        opcion=leerInt('Opcion --> ')
        match opcion:
            case 1:
                if not sw: 
                    tienda=crearTienda()
                    sw=True
                   
                else:
                    print('ya se creo una tienda')
                os.system('pause')

            case 2:
                if sw:
                    adicionarProductosTienda(tienda)
                    os.system('pause')
                else:
                    print('no se ha creado tienda')
                
            case 3:
                if sw:
                    tienda.mostrarProductos()
                    os.system('pause')
                else:
                    print('No se ha creado tienda')
            case 4:
                if sw:
                    calcularValores(tienda)
                    os.system('pause')
                else:
                    print('No se ha creado tienda')

            case 5:
                                
                if sw:
                    if serial==True:
                        cargarProductoSerializado(tienda)
                    else:
                        cargarProductosArchivo(tienda)
                    break
                else:
                    print('No se ha creado la tienda')
                    os.system('pause')
                
            case other:
                print('error opcion invalida ')

def crearTiendaTexto():
    if os.path.exists('productosh.txt'):
        productos=cargarProductosDeArchivo()
        #print(productos)
        print(f'se han cargado {len(productos)} productos')
        os.system('pause')
        tienda=Tienda(productos)
    else:
        tienda=Tienda([])
    return tienda

def crearTiendaSerializado():
    try:
        if os.path.exists('tienda2.pkl'):
            of=open('tienda2.pkl','rb')
            tienda=pickle.load(of)
            print('se crea tienda descerializado ')
            of.close()
        else:
            tienda=Tienda([])
        return tienda
    except FileNotFoundError:
        print('Archivo no encontrado ')

def cargarProductoSerializado(tienda):
    try:
        of=open('tienda2.pkl','wb')
        pickle.dump(tienda,of)
    finally:
        of.close()
        print('Se creo archivo serializado ')
        os.system('pause')
    
def crearTienda():

    while True:
        print ('Crear Tienda')
        print('------------------------------')
        print('1. Crear Tienda Serializado ')
        print('2. Crear Tienda Texto ')
        print('3. Salir ')
        print('------------------------------ ')
        
        opcion=leerInt('Opcion --> ')
        match opcion:
            case 1:
                tienda=crearTiendaSerializado()
                os.system('pause')
                return tienda
                
            case 2:
                tienda=crearTiendaTexto()
                os.system('pause')
                global serial
                serial=False
                return tienda
            case 3:
                break
            case other:
                print('error opcion invalida ')
# Ejemplo de uso
if __name__ == "__main__":
    #global serial
    serial=True
    main()
 
