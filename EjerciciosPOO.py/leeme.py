"""
COMO USAR POO CORRECTAMENTE. (Básico)

-Primero hay que definir una clase que solo guarde los datos.


 Class Carro:
    def __init__(self, marca, modelo, año)
        self.marca = marca
        self.modelo = modelo
        self.año = año
        
    #No usamos ninguna forma de introducir, manejar, o 
    alterar datos dentro de la clase.
    #Pero podemos devolver una salida __str__ si se requiere
        
        
-Segundo. Luego de crear todas las clases que vamos a utilizar
creamos una funcion por fuera de toda clase que pide los datos

def pedir_datos_carro()
    marca = input("Ingrese la marca del carro: ")
    modelo = input("Ingrese el modelo del carro: ")
    año = input("Ingrese el año del carro: ")
    return marca, modelo, año
 
-Tercer. Usamos los datos para crear los objetos:
if __name__ == "__main__":
    marca, modelo, año = pedir_datos_carro()
    mi_carro = Carro(marca, modelo, año)
    print("Carro registrado:", mi_carro.marca, mi_carro.modelo, mi_carro.año)




















"""