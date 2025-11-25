class Estudiante():
    def __init__(self,nombre,edad,grado):
        self.nombre=nombre
        self.edad=edad
        self.grado=grado
        
    def estudiar(self):
        print("Estudiando...")
        
nombre=input("Ingrese su nombre: ")
edad=input("Ingrese su edad: ")
grado=input("Ingrese su grado: ")

estudiante=Estudiante(nombre,edad,grado)
print(f"""
      DATOS DEL ESTUDIANTE: \n
      Nombre: {nombre}\n
      Edad: {edad}\n
      Grado: {grado}\n    
      """)

while True:
    estudiar=input(f"¿Quieres poner a {nombre} a estudiar?")
    if estudiar.lower()=="estudiar":
        estudiante.estudiar()
        break