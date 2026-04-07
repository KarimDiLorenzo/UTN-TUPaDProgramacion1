import random



# def elegir_palabra():
#     palabras = ["programacion", "python", "musica", "juego", "computadora", "ejercicio", "viajar","argentina","calculadora", "variable"]
#     palabra_turno = palabras[random.randint(0,9)]
#     return palabra_turno

# def guiones(elegir_palabra, letras_adivinadas):
#     resultado = ""

#     for letra in elegir_palabra:
#         if letra in letras_adivinadas:
#             resultado += letra + " "
#             print("Adivinaste una letra correctamente")

#         else:
#             resultado += "_ "
#             print( "Letra incorrecta, te quedan X intentos")

#     return resultado

# letras_adivinadas = []
# intentos = 0

# while intentos < 6:
#     letras_adivinadas = input("Ingrese una letra: ")
#     intentos+= 1
#     print(f"{guiones()}")

# import random

# palabras = ["python", "codigo", "variable", "bucle", "funcion"]
# palabra = random.choice(palabras)

# tablero = ["_"] * len(palabra)
# intentos = 6

# while intentos > 0 and "_" in tablero:

#     print("\n", " ".join(tablero))

#     letra = input("Ingrese una letra: ").lower()

#     if letra in palabra:
#         print("Correcto")
#         for i in range(len(palabra)):
#             if palabra[i] == letra:
#                 tablero[i] = letra
#     else:
#         intentos -= 1
#         print("Incorrecto. Te quedan", intentos)

# if "_" not in tablero:
#     print("Ganaste!")
# else:
#     print("Perdiste. La palabra era:", palabra)

import random
def crear_tablero(palabra):
    return ["_"] * len(palabra)

def mostrar_tablero(tablero):
    print("\n", " ".join(tablero))

def procesar_letra(palabra, tablero, letra):
    acierto = False

    for i in range(len(palabra)):
        if palabra[i] == letra:
            tablero[i] = letra
            acierto = True

    return acierto

def jugar_ahorcado():
    palabras = ["python", "codigo", "variable", "bucle", "funcion"]
    palabra = random.choice(palabras)

    tablero = crear_tablero(palabra)
    intentos = 6

    while intentos > 0 and "_" in tablero:
        mostrar_tablero(tablero)

        letra = input("Ingrese una letra: ").lower()

        if procesar_letra(palabra, tablero, letra):
            print("Correcto")
        else:
            intentos -= 1
            print("Incorrecto. Te quedan", intentos)

    if "_" not in tablero:
        print("Ganaste!")
    else:
        print("Perdiste. La palabra era:", palabra)

jugar_ahorcado()