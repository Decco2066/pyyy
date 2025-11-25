def leerMatriz():
    M=[]
    cf=int(input("Numero Filas: "))
    cc=int(input("Numero Columnas: "))
    for i in range(cf):
        aux=[]
        for j in range(cc):
            aux.append(int(input(f"Dato({i}{j}): ")))
        M.append(aux)
    return M

def leerMatriz2():
    M=[[4,21,6,8],
       [10,13,4,7],
       [4,5,7,13]]
    return M

def ObtenerSegundoCuartoPrimo(M):
    cp1=0
    sp=0
    for i in range(len(M)):
        for j in range(len(M[0])):
            if Primo(M[i][j])==True:
                cp1=cp1+1
                if cp1==2:
                    sp=M[i][j]
                elif cp1==4:
                    cp=M[i][j]
    return sp,cp
def Primo(num):
    c=1
    CD=0
    while c <= num:
        if num % c ==0:
            CD=CD+1
        c=c+1
    if CD==2:

        return True
    else:
        return False

def primosConsecutivos(P1,P2):
    if P1>P2:
        AUX=P1
        P1=P2
        P2=AUX

    sw=0
    i=P1+1
    while i<=P2 and sw==0:
        if Primo(i)==True:
            sw=1
        i=i+1    
    if sw==1:
        return False
    else:
        return True







def Fibonacci(num):
    A=0
    B=1
    T=0
    while T < num:
        T= A + B
        A = B
        B = T
    if T == num:
        return True
    else:
        return False

def obtenerFibMayMen(M):
    cf = 0
    fmay = fmen = 0
    for i in range(len( M)):
        for j in range(len(M[0])):
            if Fibonacci(M[i][j]) == True:
                cf = cf + 1
                if cf == 1:
                    fmay = M[i][j]
                    fmen = M[i][j]
                else:
                    if M[i][j] > fmay:
                        fmay = M[i][j]
                    else:
                        M[i][j] < fmen
                        fmen = M[i][j]    

    return fmay,fmen

def obtenerSumaCuentaImpares(l1,l2):
    SI=0
    CI=0
    for i in range(l1+1,l2):
        if i % 2 ==1:
            SI +=i
            CI += 1
            
    return SI,CI


    





def programaPrincipal(M):
    sp, cp = ObtenerSegundoCuartoPrimo(M)
    print(f"Segundo primo = {sp} \nCuarto primo ={cp}")
    if primosConsecutivos(sp,cp)==True:
        print(f"{sp}, {cp} Son primos consecutivos")
    else:
        print(f"{sp}, {cp} No son primos consecutivos")

def programaPrincipal2(M):
    M=leerMatriz2()
    fmay,fmen=obtenerFibMayMen(M)
    sim,cim = obtenerSumaCuentaImpares(fmen,fmay)
    if cim > 0:
        promi = sim / cim
        print("Fibonacci mayor: "+ fmay)
        print("Fibonnacci menor:" + fmen)
        print("Suma" + sim)
        print("Base" + cim) 
        print(f"promedio de impares entre {fmen} y {fmay} = {promi}")
    """CODIGO PARA EL PROGRAMA PRINCIPAL 2"""


while True:
    print("___Menú____")
    print("Seleccione una opción: ")
    print("1.Crear Matriz y mostrar primos \n2.Mostrar primos con matriz definida. \n3.Promedio entre Fibonacci")
    opcion=int(input("Seleccione una opcion:"))
    if opcion ==1:
        M = leerMatriz()
        print(M)
        programaPrincipal(M)
        break
    elif opcion == 2:
        M = leerMatriz2()
        programaPrincipal(M)
    elif opcion == 3:
        M = leerMatriz2
        programaPrincipal2(M)
        """FUNCION PROMEDIO FIBONACCI""" 
    elif opcion == 4:
        break    
    
#Programa Principal
"""M = leerMatriz2()
sp, cp = ObtenerSegundoCuartoPrimo(M)
print(f"Segundo primo = {sp} \nCuarto primo ={cp}")
if primosConsecutivos(sp,cp)==True:
    print(f"{sp}, {cp} Son primos consecutivos")
else:
    print(f"{sp}, {cp} No son primos consecutivos")

"""




