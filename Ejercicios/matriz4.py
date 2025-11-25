
def leerMatriz2():
    M=[[4,21,6,8],[10,13,4,7],[4,5,7,13]]
    return M


def obtenerFibMayMen(M):
    cf = 0
    fmay = fmen = 0
    for i in range(len( M)):
        for j in range(len(M[0])):
            if Fibonacci(M[i][j]) == True:
                cf += 1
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


def programaPrincipal2():
    M=leerMatriz2()
    fmay,fmen=obtenerFibMayMen(M)
    sim,cim = obtenerSumaCuentaImpares(fmen,fmay)
    if cim > 0:
        promi = sim / cim
        print(f"promedio de impares entre {fmen} y {fmay} = {promi}")

programaPrincipal2()