class Celular:
    def __init__(self,marca,modelo,camara):
        self.marca=marca
        self.modelo=modelo
        self.camara=camara
        
    def llamar(self):
        print(f"Estas llamando desde un {self.modelo}")

celular1=Celular("Samsung","S23","48MP")
celular2=Celular("Apple","Iphone 16","92MP")

print(celular2.modelo)
print(celular1.marca)
celular1.llamar()