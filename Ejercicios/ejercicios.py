"""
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
class Entero:
    def __init__(self, entero):
        self.entero = entero


    def determinarPrimo(self):
        n = self.entero
        if n < 2:
            return False
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False
        return True


    def determinarFibo(self):
        n = self.entero
        a, b = 0, 1
        if n == 0 or n == 1:
            return True
        while b < n:
            a, b = b, a + b
        return n == b


    def determinarPar(self):
        return self.entero % 2 == 0


    def determinarImpar(self):
        return self.entero % 2 != 0