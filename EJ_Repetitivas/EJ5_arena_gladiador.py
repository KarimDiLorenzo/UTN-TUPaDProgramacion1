nombre_jugador = ""
vida_jugador = 100
vida_enemigo = 100
cant_pociones = 3
daño_jugador = 15
daño_enemigo = 12
turno_jugador = True
vuelta = 0

print("-"*50)
print("BIENVENIDO A 'LA ARENA DEL GLADIADOR'")
print("-"*50)

while True:
    nombre_jugador = input ("Ingresá tu nombre gladiador: ").strip().capitalize()
    
    if nombre_jugador.isalpha():
        break
    else:
        print("ERROR: solo ingresar letras y no dejar vacío")

while vida_jugador and vida_enemigo > 0:
    if vuelta == 0:
        print(" === INICIO DEL COMBATE ===")
    else:
        print(" === NUEVO TURNO ===")

    print(f"{nombre_jugador} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {cant_pociones}")
    while True: 
        opcion = input('''Elija acción: 
            1. Ataque Pesado
            2. Ráfaga Veloz
            3. Curar \n''')
        print(f"Opción: {opcion}")
        if opcion.isdigit() and 1 <= int(opcion) <= 3:
            break
        else:
            print("ERROR: solo ingresar un número entre 1 y 3")
    
    opcion =int(opcion)

    match opcion:
        case 1: 
            if vida_enemigo < 20:
                daño_jugador*=1.5
                print("¡Golpe Crítico!")
            vida_enemigo-= daño_jugador
            print(f"¡Atacaste al enemigo por {daño_jugador} puntos de daño!")
        case 2: 
            for i in range(3):
                vida_enemigo-= 5
                print("Golpe conectado por 5 de daño")
        case 3: 
            if cant_pociones > 0:
                vida_jugador+= 30
                cant_pociones-= 1
            else:
                print("¡No quedan pociones!")
                vida_jugador-= daño_enemigo
    
    vida_jugador-= daño_enemigo
    print("¡El enemigo te atacó por 12 puntos de daño!\n")
    vuelta+= 1

    if vida_jugador > 0 and vida_enemigo <= 0:
        print(f"¡VICTORIA! {nombre_jugador} ha ganado la batalla")
        break
    elif vida_jugador <= 0 and vida_enemigo > 0:
        print("DERROTA. Has caído en combate")
        break