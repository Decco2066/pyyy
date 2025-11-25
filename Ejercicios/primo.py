def PrimosLista(lista):
    primos = []
    for num in lista:
        if num < 2:   # ignoramos 0, 1 y negativos
            continue
        c = 1
        CD = 0
        while c <= num:
            if num % c == 0:
                CD += 1
            c += 1
        if CD == 2:
            primos.append(num)

    if not primos:  # si no hay primos
        return [], None, None

    # primo menor y mayor
    menor = min(primos)
    mayor = max(primos)

    # posiciones en lista original y en lista primos
    pos_menor = (lista.index(menor), primos.index(menor))
    pos_mayor = (lista.index(mayor), primos.index(mayor))

    return primos, (menor, pos_menor), (mayor, pos_mayor)