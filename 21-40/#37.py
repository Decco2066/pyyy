"""
Ordenar una lista de números de menor a mayor usando sort(), y luego de mayor a menor.

Crea una lista con al menos 5 números desordenados (enteros o flotantes).
Usa .sort() para ordenarla de menor a mayor.
Muestra la lista ordenada.
Luego, ordena la misma lista de mayor a menor usando sort(reverse=True).
Muestra la lista nuevamente.
"""

numbers=[8,0.4,7,2,10,5.5,2.5,98,44,55,66,90]

numbers.sort()
print(numbers)

numbers.sort(reverse=True)
print(numbers)



