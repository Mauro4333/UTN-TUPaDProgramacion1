#Hay 2 días de atención: Lunes y Martes.
#Cada día tiene cupos fijos:
#Lunes: 4 turnos Martes: 3 turnos
#Reglas
#1. Pedir nombre del operador (solo letras).
#2. Menú repetitivo hasta salir:
#1. Reservar turno
#2. Cancelar turno (por nombre)
#3. Ver agenda del día
#4. Ver resumen general
#5. Cerrar sistema
#3. Reservar:
#Elegir día (1=Lunes, 2=Martes).
#Pedir nombre del paciente (solo letras).
#Verificar que no esté repetido en ese día (comparando con las variables ya cargadas).
#Guardar en el primer espacio libre (ej. lunes1, lunes2…).
#4. Cancelar:
#Elegir día.
#Pedir nombre del paciente (solo letras).
#Si existe, cancelar y dejar el espacio vacío ("")
# Inicialización (vacíos)
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""
martes1 = ""
martes2 = ""
martes3 = ""

operador = input("Ingrese su nombre").strip()
while operador.isalpha() == False:
    operador = input("Ingrese solo letras").strip()
while True:
    menu = input("""Ingrese un numero (1-5)
    1 para Reservar turno
    2 para Cancelar turno     
    3 para Ver agenda del día       
    4 para Ver resumen general       
    5 para Cerrar sistema       
    """).strip()
    while menu.isdigit() == False:
        menu = input("Ingrese un numero valido").strip()
    menu = int(menu)
    match menu:
        case 1:
            dia = input("Ingrese dia (1=Lunes, 2=Martes): ").strip()
            while dia not in ["1", "2"]:
                dia = input("Ingrese 1 o 2").strip()
            nombre = input("Ingrese nombre del paciente").strip()
            while nombre.isalpha() == False:
                nombre = input("Solo letras").strip()
            if dia == "1":
                if nombre == lunes1 or nombre == lunes2 or nombre == lunes3 or nombre == lunes4:
                    print("Ese nombre ya tiene turno en el Lunes")
                else:
                    if lunes1 == "":
                        lunes1 = nombre
                    elif lunes2 == "":
                        lunes2 = nombre
                    elif lunes3 == "":
                        lunes3 = nombre
                    elif lunes4 == "":
                        lunes4 = nombre
                    else:
                        print("No hay turnos disponibles en el Lunes")
            else:
                if nombre == martes1 or nombre == martes2 or nombre == martes3:
                    print("Ese nombre ya tiene turno en el Martes")
                else:
                    if martes1 == "":
                        martes1 = nombre
                    elif martes2 == "":
                        martes2 = nombre
                    elif martes3 == "":
                        martes3 = nombre
                    else:
                        print("No hay turnos disponibles el Martes")
        case 2:  
            dia = input("Ingrese dia (1=Lunes, 2=Martes)").strip()
            while dia not in ("1") and dia not in ("2"):
                dia = input("Ingrese 1 o 2").strip()
            nombre = input("Ingrese nombre a cancelar").strip()
            while nombre.isalpha() == False:
                nombre = input("Solo letras").strip()
            encontrado = False
            if dia == "1":
                if lunes1 == nombre:
                    lunes1 = ""
                    encontrado = True
                elif lunes2 == nombre:
                    lunes2 = ""
                    encontrado = True
                elif lunes3 == nombre:
                    lunes3 = ""
                    encontrado = True
                elif lunes4 == nombre:
                    lunes4 = ""
                    encontrado = True
            else:
                if martes1 == nombre:
                    martes1 = ""
                    encontrado = True
                elif martes2 == nombre:
                    martes2 = ""
                    encontrado = True
                elif martes3 == nombre:
                    martes3 = ""
                    encontrado = True
            if encontrado:
                print("Turno cancelado")
            else:
                print("No se encontro el turno")
        case 3:
            dia = input("Ingrese dia (1=Lunes, 2=Martes): ").strip()
            while dia not in ("1") and dia not in ("2"):
                dia = input("Ingrese 1 o 2: ").strip()
            if dia == "1":
                print("Agenda Lunes")
                print("Turno 1:", lunes1 if lunes1 != "" else "(libre)")
                print("Turno 2:", lunes2 if lunes2 != "" else "(libre)")
                print("Turno 3:", lunes3 if lunes3 != "" else "(libre)")
                print("Turno 4:", lunes4 if lunes4 != "" else "(libre)")
            else:
                print("Agenda Martes")
                print("Turno 1", martes1 if martes1 != "" else "(libre)")
                print("Turno 2", martes2 if martes2 != "" else "(libre)")
                print("Turno 3", martes3 if martes3 != "" else "(libre)")
        case 4:
            ocupados_lunes = 0
            ocupados_martes = 0
            if lunes1 != "": ocupados_lunes += 1
            if lunes2 != "": ocupados_lunes += 1
            if lunes3 != "": ocupados_lunes += 1
            if lunes4 != "": ocupados_lunes += 1
            if martes1 != "": ocupados_martes += 1
            if martes2 != "": ocupados_martes += 1
            if martes3 != "": ocupados_martes += 1
            print("Resumen")
            print("Lunes  Ocupados", ocupados_lunes, "Libres", 4 - ocupados_lunes)
            print("Martes  Ocupados", ocupados_martes, "Libres", 3 - ocupados_martes)
            if ocupados_lunes > ocupados_martes:
                print("Dia con mas turnos Lunes")
            elif ocupados_martes > ocupados_lunes:
                print("Dia con mas turnos Martes")
            else:
                print("Hay empate entre ambos días")
        case 5:
            print("Se esta cerrando el sistema")
            break
        case _:
            print("Ingrese un numero del 1-5")