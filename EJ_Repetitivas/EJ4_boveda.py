
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_seguidas = 0
traba = False

while True:
    nombre_agente = input("Ingrese su nombre: ")
    if nombre_agente.isalpha():
        break
    else: 
        print("ERROR: no vacío y/o solo letras \n")

print("-"*50)
print(f"BIENVENIDO AGENTE {nombre_agente} A 'ESCAPE ROOM: LA BÓVEDA'")
print("-"*50)

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    print("-"*50)
    print("ESCAPE ROOM: LA BÓVEDA")
    print("-"*50)

    while True: 
        opcion = input('''     
        1) Forzar cerradura (costo: -20 energía, -2 tiempo)
        2) Hackear panel (costo: -10 energía, -3 tiempo)
        3) Descansar (costo: +15 energía (máx 100), -1 tiempo; si alarma ON: -10
        energía extra) \n''')

        if opcion.isdigit() and 1 <= int(opcion) <= 3:
            break
        else:
            print("ERROR: debe ingresar alguna de las opciones del menú \n")

    opcion = int(opcion)
    if opcion == 1:
        forzar_seguidas += 1
    else:
        forzar_seguidas = 0


    match opcion:
        case 1:

            if traba == True:
                print("No podes forzar la cerradura porque ya se trabó...")
                continue
            


            if forzar_seguidas == 3:
                energia -= 20
                tiempo -= 2
                alarma = True
                traba = True
                print("Se trabó la cerradura...")
            else:
                riesgo_alarma = (energia < 40)
                energia -= 20
                tiempo -= 2
                print("Forzaste la cerradura...")
                
                if riesgo_alarma:
                    while True:
                        num_forzar = input("Riesgo de alarma... Ingrese un número entre 1 y 3: ")
                        if num_forzar.isdigit() and 1 <= int(num_forzar) <= 3:
                            if num_forzar == "3":
                                alarma = True
                                break
                            else:
                                cerraduras_abiertas += 1
                                break
                        else:
                            print("ERROR: debe ingresar un número entre 1 y 3")
                else:
                    cerraduras_abiertas += 1
        case 2:
            energia -=10
            tiempo -= 3
            for i in range(4):
                codigo_parcial += "A"
                print(f"Hackeando... {codigo_parcial}\n")

                if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
                    cerraduras_abiertas+= 1
                    print("Lograste hackear la contraseña!!")
                    print("Abriste una ceradura 👨🏻‍💻")
                    break

        case 3:
            energia += 5
            tiempo -= 1
            
            if energia > 100:
                energia = 100
    

            if alarma == True:
                energia -= 10
                print("Descansaste con la alarma activa... Perdes energía")
            else:
                print("Recuperaste energía!")

    print (f'''
            Estado de la partida:
            Energia = {energia}
            Tiempo restante = {tiempo}
            Cerraduras abiertas = {cerraduras_abiertas}
            Estado alarma = {alarma}
            ''')


    if cerraduras_abiertas == 3:
        print("-"*50)
        print(f"Felicidades agente {nombre_agente}!! Pudiste abrir la bóbeda")
        print("-"*50)
        break

    if energia <= 0 or tiempo <= 0:
        print("-"*50)
        print("No pudiste abrir la bóbeda... Volvé a intentando")
        print("-"*50)
        break

    if alarma == True and tiempo <= 3:
        print("-"*50)
        print("Sistema bloqueado por alarma... Volvé a intentando")
        print("-"*50)
        break
