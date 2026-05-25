import random

def llenar_arreglo(tamanio):

    arreglo = []

    for i in range(tamanio):

        numero = random.randint(10, 9999)

        arreglo.append(numero)

    return arreglo

def buscar_multiplos(arreglo, indice, minimo, maximo):

    if indice == len(arreglo):
        return minimo, maximo 

    numero = arreglo[indice]

    if numero % 3 == 0:

        if minimo is None or numero < minimo:
            minimo = numero

        if maximo is None or numero > maximo:
            maximo = numero

    return buscar_multiplos(arreglo, indice + 1, minimo, maximo)

while True:

    print("\n====== MENU ======")
    print("1. Crear arreglo")
    print("2. Mostrar arreglo")
    print("3. Calcular promedio")
    print("4. Salir")

    opcion = input("Ingrese una opcion: ")

    if opcion == "1":

        tamanio = int(input("Ingrese el tamaño del arreglo: "))

        arreglo = llenar_arreglo(tamanio)

        print("Arreglo creado correctamente")

    elif opcion == "2":

        print("\nArreglo:")
        print(arreglo)

    elif opcion == "3":

        minimo, maximo = buscar_multiplos(arreglo, 0, None, None)

        if minimo is None or maximo is None:

            print("No existen multiplos de 3")

        else:

            promedio = (minimo + maximo) / 2

            print("\nMinimo multiplo de 3:", minimo)
            print("Maximo multiplo de 3:", maximo)
            print("Promedio:", promedio)

    elif opcion == "4":

        print("Programa finalizado")
        break

    else:

        print("Opcion incorrecta")