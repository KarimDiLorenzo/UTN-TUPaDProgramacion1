lunes1, lunes2, lunes3, lunes4 = "", "", "", ""
martes1, martes2, martes3 = "", "", ""


while True:
    nombre_operador = input("Ingrese su nombre: ").upper()
    if nombre_operador.isalpha():
        break
    else: 
        print("ERROR: el nombre solo debe contener letras")

while True:
    print("-"*30)
    print(f"BIENVENIDO '{nombre_operador}'")
    print("-"*30)

    print("Seleccione una opción del menú \n")
    opcion = input ("1) Reservar turno 2) Cancelar turno 3) Agenda diaria 4) Resumen 5) Salir \n")
    
    if opcion.isdigit() and "0" < opcion <= "5":

        match opcion:
            case "1":
                while True:
                    dia = input("Elija el día para el turno, ingrese 1 o 2 (1-Lunes 2-Martes): ")
                
                    if dia.isdigit() and dia=="1" or dia=="2":
                        nombre_paciente = input("Ingrese el nombre del paciente: ").capitalize()
                        print()
                        
                        if nombre_paciente.isalpha(): 
                            if dia =="1": 
                                if (nombre_paciente == lunes1 or 
                                    nombre_paciente == lunes2 or 
                                    nombre_paciente == lunes3 or 
                                    nombre_paciente == lunes4  ): 
                                    print("Paciente ya cargado el día Lunes \n")
                                    break
                                
                                if lunes1 == "":
                                    lunes1 = nombre_paciente
                                    print("Paciente cargado en el primer turno del Lunes \n")
                                elif lunes2 == "":
                                    lunes2 = nombre_paciente
                                    print("Paciente cargado en el segundo turno del Lunes \n")
                                elif lunes3 == "":
                                    lunes3 = nombre_paciente
                                    print("Paciente cargado en el tercer turno del Lunes \n")
                                elif lunes4 == "":
                                    lunes4 = nombre_paciente
                                    print("Paciente cargado en el cuarto turno del Lunes \n")
                                break   
                            
                            if dia =="2": 
                                if (nombre_paciente == martes1 or 
                                    nombre_paciente == martes2 or 
                                    nombre_paciente == martes3  ): 
                                    print("Paciente ya cargado el día Martes \n")
                                    break
                                
                                if martes1 == "":
                                    martes1 = nombre_paciente
                                    print("Paciente cargado en el primer turno del Martes \n")
                                elif martes2 == "":
                                    martes2 = nombre_paciente
                                    print("Paciente cargado en el segundo turno del Martes \n")
                                elif martes3 == "":
                                    martes3 = nombre_paciente
                                    print("Paciente cargado en el tercer turno del Martes \n")
                            break             
                        else:
                            print("ERROR: solo debe ingresar letras \n")
                    else:
                        print("ERROR: debe ingresar 1 o 2 \n")
                
            case "2":
                    while True:
                        dia = input("Elija el día para cancelar el turno, ingrese 1 o 2 (1-Lunes 2-Martes): ")
                        if dia.isdigit() and dia=="1" or dia=="2":
                            nombre_paciente = input("Ingrese el nombre del paciente: ").capitalize()
                            print()

                            if nombre_paciente.isalpha(): 
                                if dia == "1":
                                    if (nombre_paciente != lunes1 and 
                                        nombre_paciente != lunes2 and 
                                        nombre_paciente != lunes3 and 
                                        nombre_paciente != lunes4  ):
                                        print("ERROR: no hay ningún paciente con ese nombre cargado el Lunes \n")
                                        break

                                    if lunes1 == nombre_paciente:
                                        lunes1 = ""
                                        print("Paciente borrado del primer turno del Lunes \n")
                                    elif lunes2 == nombre_paciente:
                                        lunes2 = ""
                                        print("Paciente borrado del segundo turno del Lunes \n")
                                    elif lunes3 == nombre_paciente:
                                        lunes3 = ""
                                        print("Paciente borrado del tercer turno del Lunes \n")
                                    elif lunes4 == nombre_paciente:
                                        lunes4 = ""
                                        print("Paciente borrado del cuarto turno del Lunes \n")
                                
                                if dia == "2":
                                    if (nombre_paciente != martes1 and 
                                        nombre_paciente != martes2 and 
                                        nombre_paciente != martes3   ):
                                        print("ERROR: no hay ningún paciente con ese nombre cargado el Martes \n")
                                        break

                                    if martes1 == nombre_paciente:
                                        martes1 = ""
                                        print("Paciente borrado del primer turno del Martes \n")
                                    elif martes2 == nombre_paciente:
                                        martes2 = ""
                                        print("Paciente borrado del segundo turno del Martes \n")
                                    elif martes3 == nombre_paciente:
                                        martes3 = ""
                                        print("Paciente borrado del tercer turno del Martes \n")
                                break

                            else:
                                print("ERROR: solo debe ingresar letras \n")
                        else:
                            print("ERROR: debe ingresar 1 o 2 \n") 
                        

            case "3":
                while True:
                    dia = input("Elija el día para ver los turnos, ingrese 1 o 2 (1-Lunes 2-Martes): ")
                    if dia.isdigit() and dia=="1" or dia=="2":
                        if dia == "1":
                            if lunes1 == "":
                                lunes1 = "Vacio"
                            if lunes2 == "":
                                lunes2 = "Vacio"
                            if lunes3 == "":
                                lunes3 = "Vacio"
                            if lunes4 == "":
                                lunes4 = "Vacio"
                            print(f"Pacientes Lunes: 1° {lunes1}, 2° {lunes2}, 3° {lunes3}, 4° {lunes4} \n")
                            break
                        elif dia == "2":
                            if martes1 == "":
                                martes1 = "Vacio"
                            if martes2 == "":
                                martes2 = "Vacio"
                            if martes3 == "":
                                martes3 = "Vacio"
                            print(f"Pacientes Martes: 1° {martes1}, 2° {martes2}, 3° {martes3}")
                            break
                    else:
                        print("ERROR: debe ingresar 1 o 2 \n") 
                
            case "4": 
                cant_turnos_disp_lunes = 0
                cant_turnos_ocup_lunes = 0
                cant_turnos_disp_martes = 0
                cant_turnos_ocup_martes = 0
                
                if lunes1 != "":
                    cant_turnos_ocup_lunes += 1
                else:
                    cant_turnos_disp_lunes += 1
                
                if lunes2 != "":
                    cant_turnos_ocup_lunes += 1
                else:
                    cant_turnos_disp_lunes += 1
                
                if lunes3 != "":
                    cant_turnos_ocup_lunes += 1
                else:
                    cant_turnos_disp_lunes += 1
                
                if lunes4 != "":
                    cant_turnos_ocup_lunes += 1
                else:
                    cant_turnos_disp_lunes += 1
            
                if martes1 != "":
                    cant_turnos_ocup_martes += 1
                else:
                    cant_turnos_disp_martes += 1
                
                if martes2 != "":
                    cant_turnos_ocup_martes += 1
                else:
                    cant_turnos_disp_martes += 1
                
                if martes3 != "":
                    cant_turnos_ocup_martes += 1
                else:
                    cant_turnos_disp_martes += 1

                print(f"Lunes: {cant_turnos_disp_lunes} libres -- {cant_turnos_ocup_lunes} ocupados")
                print(f"Martes: {cant_turnos_disp_martes} libres -- {cant_turnos_ocup_martes} ocupados")

                if cant_turnos_ocup_lunes == cant_turnos_ocup_martes:
                    print("Ambos días tienen la misma cantidad de turnos")
                elif cant_turnos_ocup_lunes > cant_turnos_ocup_martes:
                    print("Día con más turnos: Lunes")
                else:
                    print("Día con más turnos: Martes")

            case "5":
                print("Gracias por usar el sistema de gestión")
                break
    else:
        print("ERROR: valor fuera de rango, debe ingresar solo algunas de las opciones del menú \n")
    
print(f"Pacientes Lunes: {lunes1}, {lunes2}, {lunes3}, {lunes4} \n")
print(f"Pacientes Martes: {martes1}, {martes2}, {martes3}")