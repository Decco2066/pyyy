"""
Estás organizando una lista de compras. Irás haciendo varias operaciones sobre ella, 
usando los métodos que aprendiste: insert(), pop(), sort(), reverse().

Crear la lista de compras.
Insertar un nuevo producto al principio.
Eliminar el último producto.
Ordenar la lista alfabéticamente.
Invertir el orden de la lista.
"""

compras=[]

while True:
    añadir=input("Ingresa un producto o pulse n para terminar: ")
    if añadir.lower()=="n":
        break
    compras.append(añadir)
    
print(compras)

print("Se insertara un producto por defecto:")
compras.insert(0,"galletas")
print(compras)

print("Se eliminara un el ultimo producto por defecto:")
compras.pop()
print(compras)

eliminado = compras.pop()
print(f"Se eliminó el producto: {eliminado}")

while True:
    confirmacion1=input("¿Desea ordenar la lista por orden alfabetico (pulse s/n)? ")
    if confirmacion1.lower()=="s":
        compras.sort()
        break
    elif confirmacion1=="n":
        break
    
print(compras)

while True:
    confirmacion2=input("¿Desea invertir el orden de la lista?: (pulse s/n) ")
    if confirmacion2.lower()=="s":
        compras.reverse()
        break
    elif confirmacion2.lower()=="n":
        break
    
print(compras)
    
    


    