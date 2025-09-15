import os
os.system("CLS")

def lista_sin_repetidos():
    n = int(input("¿Cuántos números quieres ingresar? "))

    lista = []

    for i in range(1, n + 1):
        numero = int(input(f"Escribe el número {i}: "))
        lista.append(numero)

    sin_repetidos = []
    for num in lista:
        if num not in sin_repetidos:
            sin_repetidos.append(num)

    print("\nLista original:", lista)
    print("Lista sin repetidos:", sin_repetidos)

lista_sin_repetidos()

os.system("Pause")