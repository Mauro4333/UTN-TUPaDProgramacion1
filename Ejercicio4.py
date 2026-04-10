#Variables iniciales (NO se piden por teclado)
#energia = 100
#tiempo = 12
#cerraduras_abiertas = 0
#alarma = False
#codigo_parcial = ""
#Validaciones obligatorias
#No usar try/except.
#Pedir nombre del agente y validar con .isalpha() en un while.
#Validar opciones del menú y cualquier número pedido con .isdigit() en un
#while.
#El juego debe funcionar con estructuras secuenciales, condicionales y
#repetitivas (puede usar funciones propias del lenguaje como .lower(), len(),
#formateo, etc.).
#Regla anti-spam (muy importante)
#Para evitar que el jugador gane eligiendo “Forzar cerradura” 3 veces seguidas al
#iniciar:
#Si el jugador elige Forzar cerradura (opción 1) 3 veces seguidas, entonces:se cobra el costo normal (-20 energía, -2 tiempo),
#NO abre cerradura, y
#se activa la alarma automáticamente (alarma = True) porque “la cerradura se
#trabó”.
#Si el jugador elige opción 2 o 3, se corta la racha de “forzar seguidas”.
#Menú de acciones (se repite mientras el juego siga)
#El juego continúa mientras:
#energia > 0, tiempo > 0, cerraduras_abiertas < 3
#y no esté bloqueado por alarma.
#En cada turno mostrar el estado y el siguiente menú:
#1. Forzar cerradura (costo: -20 energía, -2 tiempo)
#Si la energía está por debajo de 40, hay “riesgo de alarma”:
#pedir un número 1-3 (validado). Si elige 3 → alarma=True.
#Si no hay alarma, abre 1 cerradura.
#Regla anti-spam: si es la 3ra vez seguida forzando, se activa alarma y
#no abre.
#2. Hackear panel (costo: -10 energía, -3 tiempo)
#o Debe usar un for de 4 pasos mostrando progreso.
#o En cada paso sumar una letra al codigo_parcial (por ejemplo “A”).
#o Si len(codigo_parcial) >= 8, se abre automáticamente 1 cerradura si
#todavía faltan.
#3. Descansar (costo: +15 energía (máx 100), -1 tiempo; si alarma ON: -10
#energía extra)
#Regla de bloqueo por alarma
#Si alarma == True y tiempo <= 3 y todavía no se abrió la bóveda, el sistema
#se bloquea y se pierde.
#Condiciones de fin
#Si cerraduras_abiertas == 3 → VICTORIA
#Si energia <= 0 o tiempo <= 0 → DERROTA
#Si se bloquea por alarma → DERROTA (bloqueo)
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
racha_forzar = 0

nombre = input("Ingrese nombre del agente ").strip()
while not nombre.isalpha():
    nombre = input("Ingrese nombre valido ").strip()
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        print("Sistema bloqueado Derrota")
        break
    print(f"\nAgente: {nombre}")
    print(f"Energia {energia}  Tiempo {tiempo}  Cerraduras {cerraduras_abiertas}  Alarma {alarma}")
    print("1 Forzar cerradura")
    print("2 Hackear panel")
    print("3 Descansar")
    opcion = input("Seleccione opcion ").strip()
    while not opcion.isdigit() or (opcion != "1" and opcion != "2" and opcion != "3"):
        opcion = input("Seleccione opcion valida: ").strip()
    if opcion == "1":
        racha_forzar += 1
        energia -= 20
        tiempo -= 2
        if racha_forzar == 3:
            alarma = True
            print("La cerradura se trabo y se activo la alarma")
        else:
            if energia < 40:
                riesgo = input("Riesgo de alarma. Elija numero 1-3: ").strip()
                while not riesgo.isdigit() or (riesgo != "1" and riesgo != "2" and riesgo != "3"):
                    riesgo = input("Numero valido 1-3: ").strip()
                if riesgo == "3":
                    alarma = True
                    print("Se activo la alarma")
                else:
                    if not alarma:
                        cerraduras_abiertas += 1
                        print("Cerradura abierta")
            else:
                if not alarma:
                    cerraduras_abiertas += 1
                    print("Cerradura abierta")
    elif opcion == "2":
        racha_forzar = 0
        energia -= 10
        tiempo -= 3
        for i in range(4):
            codigo_parcial += "A"
            print(f"Progreso hackeo: {codigo_parcial}")
        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("Se abrio una cerradura automaticamente")
    elif opcion == "3":
        racha_forzar = 0
        energia += 15
        if energia > 100:
            energia = 100
        tiempo -= 1
        if alarma:
            energia -= 10
if cerraduras_abiertas == 3:
    print("Victoria")
elif energia <= 0 or tiempo <= 0:
    print("Derrota")