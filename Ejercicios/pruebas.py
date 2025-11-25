"""
Jhan Carlos Piandoy Jurado
Taller ejercicio con POO




Class Lista
Atributo - Lista
Metodos:
listaPrimos
listaFibo
mayor
menor
sinRepetidos
unionListas
vecesQueserRepite
datoMasRepetido
datosMasRepetidos

Class Entero
Atributo - Entero
Metodos:
determinarPrimo
determinarFibo
determinarPar
determinarImpar

Class Matriz
atributo - Matriz
Metodos:
listaMatriz
listaFilasPares
listaColumnasImpares



"""


class Matriz:
    def __init__(self,mat):
        self.matriz = mat
    
    def listaMatriz(self):
        lm = []
        for fila in self.matriz:
            for ele in fila:
                lm.append(ele)
        return lm

    def listaFilasPares(self):
        filas_pares = []
        for fila in self.matriz:
            pares = True
            for ele in fila:
                if not Entero(ele).determinarPar():
                    pares = False
                    break
            if pares:
                filas_pares.append(fila)
        return filas_pares
    
    def listaColumnaImpares(self):
        columnas_impares = []
        if not self.matriz:
            return columnas_impares

        num_columnas = len(self.matriz[0])

        for j in range(num_columnas):
            columna = []
            todos_impares = True
            for i in range(len(self.matriz)):
                ele = self.matriz[i][j]
                columna.append(ele)
                if not Entero(ele).determinarImpar():
                    todos_impares = False
            if todos_impares:

                for ele in columna:
                    columnas_impares.append(ele)

        return columnas_impares    


class Entero():
    contadorEnteros = 0
    def __init__(self, ent):
        self.entero= ent
        Entero.contadorEnteros += 1

    def determinarPrimo(self):
        b=0
        c=2
        while c < self.entero and b==0:
            if self.entero%c ==0:

                b=1
            else:
                c+=1
        if self.entero>1 and b==0:
            return True
        else:
            return False
        
    def determinarFibo(self):
        A=0
        B=1
        T=0
        while T < self.entero:
            T= A + B
            A = B
            B = T
        if T == self.entero:
            return True
        else:
            return False    
         
        

    
    def determinarPar(self):
        if self.entero%2==0:
            return True
        else:
            return False
        
    def determinarImpar(self):
        return self.entero % 2 != 0        
        


class Lista():
    def __init__(self, list):
        self.lista = list

    def listaPrimos(self):
        lp= []
        for ele in self.lista:
            oe1 = Entero(ele)
            if oe1.determinarPrimo():
                lp.append(ele)
        return lp
    
    def listaFibo(self):
        lf = []
        for ele in self.lista:
            oe1 = Entero(ele)
            if oe1.determinarFibo():
                lf.append(ele)
        return lf
    
    def listaPar(self):
        lpa = []
        for i in range(len(self.lista)):
            if Entero(self.lista[i]).determinarPar():
                lpa.append(self.lista[i])
        return lpa
    
    def listaSinRepetidos(self):
        s1 = set(self.lista)
        return list(s1)
    
    def mayorLista(self):
        mayor = self.lista[0]
        for ele in self.lista:
            if ele > mayor:
                mayor = ele
        return mayor
    def menorLista(self):
        menor = self.lista[0]
        for ele in self.lista:
            if ele < menor:
                menor = ele
        return menor
    
    def masRepetido(self):
        lc = []
        mayor = 0
        for ele in self.lista():
            if(ele in lc) == False:
                con = self.lista(ele)
                if con > mayor:
                    mayor = con
                    dmay = ele
                lc.append(ele)
        return dmay,mayor
    
    def datosRepetidos(self):
        dr = {}
        for ele in self.lista:
            if ele not in dr:
                dr[ele] = 1       
            else:
                dr[ele] += 1     
        return dr
                
                
                
    def unionListas(self, otra_lista):
        resultado = self.listaSinRepetidos()
        for ele in otra_lista:
            if ele not in resultado:
                resultado.append(ele)
        return resultado
                    
    def vecesQueSeRepite(self, valor):
        contador = 0
        for ele in self.lista:
            if ele == valor:
                contador += 1
        return contador
    
    def datoMasRepetido(self):
        max_repeticiones = 0
        dato_max = None
        for ele in self.lista:
            veces = self.vecesQueSeRepite(ele)
            if veces > max_repeticiones:
                max_repeticiones = veces
                dato_max = ele
        return dato_max, max_repeticiones    
    
    def datosMasRepetidos(self):
        frecuencias = {}
        for ele in self.lista:
            if ele not in frecuencias:
                frecuencias[ele] = self.vecesQueSeRepite(ele)

        max_repeticiones = max(frecuencias.values())
        resultado = []
        for ele, rep in frecuencias.items():
            if rep == max_repeticiones:
                resultado.append(ele)
        return resultado

    def ascendente(self):
        lista = self.lista
        n = len(lista)
        for i in range(n-1):
            for j in range(n-1-i):
                if lista[j] > lista[j+1]:
                    lista[j], lista[j+1] = lista[j+1], lista[j]
        return lista
    
    def descendente(self):
        lista = self.lista  
        n = len(lista)
        for i in range(n-1):
            for j in range(n-1-i):
                if lista[j] < lista[j+1]:
                    lista[j], lista[j+1] = lista[j+1], lista[j]
        return lista
    
    def interseccionListas(self, otra_lista):
        resultado = []
        for ele in self.lista:
            if ele in otra_lista and ele not in resultado:
                resultado.append(ele)
        return resultado


#------------------------------------EJERCICIO 1----------------------------------------------#
def ejercicio1():
    M1 = [
        [2, 4, 5, 6],
        [7, 8, 9, 11],
        [13, 14, 15, 2],
        [17, 19, 5, 23]
    ]
    Om = Matriz(M1)
    lm1 = Om.listaMatriz()
    Olist = Lista(lm1)
    primos = Olist.listaPrimos()
    primos_sin_rep = Lista(primos).listaSinRepetidos()
    print("Primos sin repetidos:", primos_sin_rep)

#------------------------------------EJERCICIO 2----------------------------------------------#

def ejercicio2():
    M2=[[1, 2, 4],
        [3, 5, 8],
        [13, 21, 7]]
    
    om2=Matriz(M2)
    lm2=om2.listaMatriz()
    m2list = Lista(lm2)
    fibo = m2list.listaFibo()
    fl= Lista(fibo)
    fla = fl.ascendente()
    
    print("Fibonaci de la matriz orden ascentendete: ", fla)



#------------------------------------EJERCICIO 3----------------------------------------------#

def ejercicio3():
    
    M1 = [
        [2, 4, 5, 6],
        [7, 8, 9, 11],
        [13, 14, 15, 2],
        [17, 19, 5, 23]
    ]    

    M2=[[1, 2, 4],
        [3, 5, 8],
        [13, 21, 7]]
    
    
    Om = Matriz(M1)
    lm1 = Om.listaMatriz()
    Olist = Lista(lm1)
    primos = Olist.listaPrimos()

    
    om2=Matriz(M2)
    lm2=om2.listaMatriz()
    m2list = Lista(lm2)
    primos2 = m2list.listaPrimos()

    union = Lista(primos).unionListas(primos2)
    srp = Lista(union).listaSinRepetidos()
    print("Lista Primos sin repetidos: ", srp)
    
#------------------------------------EJERCICIO 4----------------------------------------------#    

def ejercicio4():
    M1 = [
        [2, 4, 5, 6],
        [7, 8, 9, 11],
        [13, 14, 15, 2],
        [17, 19, 5, 23]
    ]    

    M2=[[1, 2, 4],
        [3, 5, 8],
        [13, 21, 7]]    
    
    Om = Matriz(M1)
    lm1 = Om.listaMatriz()
    Olist = Lista(lm1)
    lfib = Olist.listaFibo()
    
    om2=Matriz(M2)
    lm2=om2.listaMatriz()
    m2list = Lista(lm2)
    lfib2 = m2list.listaFibo()
    int = Lista(lfib).interseccionListas(lfib2)
    intsr = Lista(int).listaSinRepetidos()
    intsrd = Lista(intsr).descendente()
    print("Interseccion Fibonacci: ", intsrd)
#------------------------------------EJERCICIO 5----------------------------------------------#    

def ejercicio5():
    M = [
        [2, 3, 4],
        [6, 7, 8],
        [10, 11, 12]
    ]
    V = [4, 10, 12, 2, 14]
    
    Om = Matriz(M)
    lm1 = Om.listaMatriz()
    lm = Lista(lm1).listaPar()
    lv = Lista(V).listaPar()
    uni = Lista(lm).unionListas(lv)
    ulvm = Lista(uni).listaSinRepetidos()
    print("Union pares sin repetidos:", ulvm)       
    
    
#------------------------------------EJERCICIO 6----------------------------------------------#     
    
def ejercicio6():
    M = [
        [2, 3, 4, 2],
        [6, 7, 2, 4],
        [4, 2, 3, 6]
    ]
    
    dict = Lista(Matriz(M).listaMatriz()).datosRepetidos()
    print(dict)
    
#------------------------------------EJERCICIO 7----------------------------------------------#     
    
def ejercicio7():
    M = [
        [2, 3, 4, 2],
        [6, 7, 2, 4],
        [4, 2, 3, 6]
    ]
    print(Lista(Lista(Matriz(M).listaMatriz()).listaPrimos()).datosRepetidos())
    
#------------------------------------EJERCICIO 8----------------------------------------------#         
    
def ejercicio8():
    M = [
        [2, 3, 4, 5],
        [8, 13, 2, 3],
        [21, 1, 3, 5]
    ]
    V = [1, 2, 3, 5, 8, 13, 21, 3, 5, 5]
    
    fibmr = Lista(Lista(Matriz(M).listaMatriz() + V).listaFibo()).datoMasRepetido()
    print(fibmr)
    
#------------------------------------EJERCICIO 9----------------------------------------------#     

def ejercicio9():
    M1 = [
        [2, 3, 4, 5],
        [7, 11, 2, 13]
    ]
    M2 = [
        [17, 19, 23, 2],
        [3, 5, 7, 11]
    ]

    
    primr = Lista(Lista(Matriz(M1).listaMatriz() + Matriz(M2).listaMatriz()).listaPrimos()).datoMasRepetido() 
    print(primr)
    
#------------------------------------EJERCICIO 10----------------------------------------------#

def ejercicio10():
    M1 = [
        [2, 4, 6, 8],
        [3, 5, 7, 9],
        [11, 13, 15, 17]
    ]
    M2 = [
        [19, 21, 23, 25],
        [2, 3, 5, 7],
        [29, 31, 33, 35]
    ]
    

    lpfpsra = Lista(Lista(Lista(Matriz(Matriz(M1).listaFilasPares()).listaMatriz() + Matriz(Matriz(M2).listaFilasPares()).listaMatriz()).listaPrimos()).listaSinRepetidos()).ascendente()

    print(lpfpsra)
    
    
def menu_principal():
    while True:
        print("\n--- MENÚ DE EJERCICIOS ---")
        print("1. Obtener primos sin repetidos de una matriz")
        print("2. Ejercicio 2")
        print("3. Ejercicio 3")
        print("4. Ejercicio 4")
        print("5. Ejercicio 5")        
        print("6. Ejercicio 6")
        print("7. Ejercicio 7")
        print("8. Ejercicio 8")
        print("9. Ejercicio 9")   
        print("10. Ejercicio 10")             
        print("0. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            ejercicio1()
        
        elif opcion =="2":
            ejercicio2()
        
        elif opcion =="3":
            ejercicio3()
        elif opcion =="4":
            ejercicio4() 
        elif opcion =="5":
            ejercicio5()
                                   
        elif opcion =="6":
            ejercicio6()
        elif opcion =="7":
            ejercicio7() 
        elif opcion =="8":
            ejercicio8() 
            
        elif opcion =="9":
            ejercicio9() 
        elif opcion == "10":
            ejercicio10()
                       
                                   
        elif opcion == "0":
            print("")
            break
        else:
            print("Opción no válida, intente de nuevo.")

menu_principal()