import sys

usuario_correcto = "alumno"
clave_correcta = "python1234"
intentos = 0 

while intentos < 4:
    print(f"Intento {intentos+1}/3")
    usuario = input("Ingrese su usuario: ")
    clave = input ("Ingrese su contraseña: ")
    
    if usuario!= usuario_correcto or clave != clave_correcta:
        intentos+=1
        print("ERROR: credenciales inválidas\n")
        
    elif usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso concedido\n")
        break
    
    if intentos == 3:
        sys.exit("Cuenta bloqueada")

while True:
    print("Seleccione una opción del menú")
    opcion = input("1) Estado inscripción 2) Cambiar clave 3) Mensaje 4) Salir \n")

    if opcion.isdigit():
        if opcion<="4":
            match opcion:
                case "1": 
                    print("Se encuentra inscripto \n")

                case "2":
                    while True:
                        clave_nueva = input("Ingrese su nueva contraseña, mínimo debe tener 6 caracteres: ")
                        if len(clave_nueva)>=6:
                            clave_confirmacion = input("Repita su nueva contraseña: ")
                            if clave_nueva == clave_confirmacion:
                                print("Clave cambiada con éxito\n")
                                break
                            else:
                                print("ERROR: las contraseñas no coinciden\n")
                        else: 
                            print("ERROR: mínimo 6 caracteres\n")
        
                case "3":
                    print(" 'Somos lo que pensamos y atraemos lo que somos' \n")

                case "4":
                    print ("Gracias por usar el campus")
                    break
        else:
            print("ERROR: opción fuera de rango\n")
    else:
        print("ERROR: ingrese un número válido\n")